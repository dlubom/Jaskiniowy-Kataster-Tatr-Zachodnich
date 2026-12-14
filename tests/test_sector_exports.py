from __future__ import annotations

import json
from pathlib import Path
from zipfile import ZipFile

import pytest
from test_gps_catalog import update_database

from jktz.exports.sector_config import HISTORICAL_ENTRANCES, LABELS
from jktz.exports.sectors import assignments, build_sector_zip
from jktz.gps_catalog import load_snapshot, read_catalogue
from jktz.metadata.identity import ObjectRef, SurveyIdentity
from jktz.packaging import build_release_zip
from jktz.reporting import CheckFailed
from jktz.validation import metadata

EXTENSIONS = (".shp", ".shx", ".dbf", ".prj")


def survey(prefix, cave, oid):
    return SurveyIdentity("underground", cave, (ObjectRef(f":{prefix}:Part:0", oid),))


@pytest.fixture
def project(tmp_path):
    gps = tmp_path / "GPS #1"
    gps.mkdir()
    (gps / "best-measurements.csv").write_text(
        "object_id,cave_id,system_cave_id\n"
        "KSW-0001,C-0001,\nKSW-0002,C-0002,\n"
        "MLZ-0068,C-0648,C-0295\nMTW-0010,C-0020,C-0295\n",
        encoding="utf-8",
    )
    update_database(
        gps,
        """
        CREATE TABLE caves (fid INTEGER PRIMARY KEY, cave_id, name, system_cave_id);
        INSERT INTO caves VALUES
            (1, 'C-0001', 'A', NULL), (2, 'C-0002', 'B', NULL),
            (3, 'C-0295', 'System', NULL), (4, 'C-0648', 'First', 'C-0295'),
            (5, 'C-0020', 'Second', 'C-0295');
        CREATE TABLE objects (fid INTEGER PRIMARY KEY, object_id, name, cave_id, category);
        INSERT INTO objects VALUES
            (1, 'KSW-0001', NULL, 'C-0001', 'jaskinia_otwor'),
            (2, 'KSW-0002', NULL, 'C-0002', 'jaskinia_otwor'),
            (3, 'MLZ-0068', NULL, 'C-0648', 'jaskinia_otwor'),
            (4, 'MTW-0010', NULL, 'C-0020', 'jaskinia_otwor');
        CREATE TABLE best (object_id, cave_id, system_cave_id, sector_code, sector_name);
        INSERT INTO best VALUES
            ('KSW-0001', 'C-0001', NULL, 'PL', 'Polska poza sektorami'),
            ('KSW-0002', 'C-0002', NULL, 'SK', 'Słowacja poza sektorami'),
            ('MTW-0010', 'C-0020', 'C-0295', 'MTW', 'Miętusia'),
            ('MLZ-0068', 'C-0648', 'C-0295', 'MLZ', 'Mała Łąka');
        """,
    )
    ids = {
        Path("A.SRV"): survey("ZbojnickaTurnia", "C-0001", "KSW-0001"),
        Path("B.SRV"): survey("Biala", "C-0001", "KSW-0001"),
        Path("C.SRV"): survey("Psia", "C-0002", "KSW-0002"),
        Path("D.SRV"): survey("WielkaSniezna", "C-0295", "MTW-0010"),
        Path("E.SRV"): SurveyIdentity("surface", None, (ObjectRef("Psia:2", "KSW-0001"),)),
    }
    directory = tmp_path / "exports/caves"
    directory.mkdir(parents=True)
    for stem in ("Psia", "WielkaSniezna", "ZbojnickaTurnia", "Biala"):
        for ext in EXTENSIONS:
            (directory / (stem + ext)).write_bytes(b"\xff\0" + (stem + ext).encode())
    return directory, ids, gps


def inputs(project):
    directory, ids, gps = project
    snapshot = load_snapshot(gps)
    return directory, ids, read_catalogue(snapshot), snapshot


def test_sector_and_map_zip_are_disjoint_and_lossless(project, tmp_path, capsys):
    directory, *_ = project
    before = {p.name: p.read_bytes() for p in directory.iterdir()}
    target = tmp_path / "JKTZ-sektory-test.zip"
    build_sector_zip(target, *inputs(project))
    assert "SK — Słowacja poza sektorami" in capsys.readouterr().out
    expected = {
        "PL": [("Biala", "Biała"), ("ZbojnickaTurnia", "W Zbójeckiej Turni")],
        "SK": [("Psia", "Psia")],
        "MLZ": [("WielkaSniezna", "Wielka Śnieżna")],
    }
    members = []
    with ZipFile(target) as z:
        for folder, entries in expected.items():
            manifest = f"{folder}/files.json"
            members.append(manifest)
            text = z.read(manifest).decode("utf-8")
            assert not text.startswith("\ufeff")
            assert json.loads(text) == {
                "files": [{"path": stem + ".shp", "label": label} for stem, label in entries]
            }
            for stem, label in entries:
                assert label in text
                for ext in EXTENSIONS:
                    path = f"{folder}/{stem}{ext}"
                    members.append(path)
                    assert z.read(path) == before[stem + ext]
        assert sorted(z.namelist()) == sorted(members)
    with ZipFile(build_release_zip("test", root=tmp_path)) as main:
        assert target.name not in main.namelist()
        # jktz-mapa scans this prefix recursively.
        assert sorted(n for n in main.namelist() if n.startswith("exports/caves/")) == sorted(
            "exports/caves/" + n for n in before
        )


def test_representative_tracks_best_even_without_a_traverse_to_that_entrance(project):
    update_database(project[2], "UPDATE best SET sector_code='KSZ' WHERE object_id='MLZ-0068';")
    assert assignments(*inputs(project))["WielkaSniezna"].code == "KSZ"


@pytest.mark.parametrize(
    ("sql", "reason"),
    [
        ("DROP TABLE best", "best.sector_code"),
        ("UPDATE best SET sector_code='../'", "sector_code"),
        ("UPDATE best SET sector_name=NULL", "sector_name"),
        ("UPDATE best SET sector_code='SK'", "sector_name"),
        ("UPDATE best SET cave_id='C-0002'", "inconsistent"),
        ("UPDATE best SET system_cave_id=NULL", "inconsistent"),
        ("INSERT INTO best SELECT * FROM best", "duplicate"),
        ("DELETE FROM best WHERE object_id='KSW-0002'", "KSW-0002"),
        (
            "UPDATE best SET sector_code='KSW',sector_name='New' WHERE object_id='KSW-0001';"
            "INSERT INTO objects VALUES(5,'PL-0010',NULL,'C-0001','jaskinia_otwor');"
            "INSERT INTO best VALUES ('PL-0010','C-0001',NULL,'PL','Polska');",
            "C-0001.*HISTORICAL_ENTRANCES",
        ),
    ],
)
def test_bad_catalogue_fails_closed(project, sql, reason):
    update_database(project[2], sql)
    with pytest.raises(CheckFailed, match=reason):
        assignments(*inputs(project))


def test_wrong_historical_member(project, monkeypatch):
    monkeypatch.setitem(HISTORICAL_ENTRANCES, "C-0295", "KSW-0002")
    with pytest.raises(CheckFailed, match="KSW-0002"):
        assignments(*inputs(project))


def test_missing_or_conflicting_binding(project, monkeypatch):
    directory, ids, _ = project
    monkeypatch.delitem(LABELS, "Psia")
    with pytest.raises(CheckFailed, match="LABELS.*Psia"):
        assignments(*inputs(project))
    ids[Path("F.SRV")] = survey("Psia", "C-0001", "KSW-0001")
    with pytest.raises(CheckFailed, match="conflicting"):
        assignments(*inputs(project))
    ids[Path("F.SRV")] = survey("Psia", "C-0001", "KSW-0002")
    with pytest.raises(CheckFailed, match="does not match"):
        assignments(*inputs(project))
    del ids[Path("F.SRV")]
    (directory / "Psia.shp").rename(directory / "Unknown.shp")
    with pytest.raises(CheckFailed, match="Psia.*Unknown"):
        assignments(*inputs(project))


@pytest.mark.parametrize("ext", EXTENSIONS[1:])
def test_missing_sidecar(project, tmp_path, ext):
    (project[0] / ("Psia" + ext)).unlink()
    with pytest.raises(CheckFailed, match="Psia" + ext):
        build_sector_zip(tmp_path / "out.zip", *inputs(project))


def test_labels_cover_current_underground_entrances():
    identities = metadata.check(Path(__file__).parents[1] / "Poligony")
    prefixes = {
        ref.station_id.lstrip(":").partition(":")[0]
        for survey in identities.values()
        if survey.kind == "underground"
        for ref in survey.object_refs
    }
    assert prefixes == LABELS.keys()
    assert LABELS["LodowaWCiemniaku"] == "Lodowa w Ciemniaku"
    assert LABELS["Wysoka7Progow"] == "Wysoka"
    assert HISTORICAL_ENTRANCES.items() >= {
        ("C-0078", "KSZ-0112"),
        ("C-0295", "MLZ-0068"),
        ("C-1049", "MTZ-0015"),
    }


@pytest.mark.parametrize("change", ["missing", "extra", "damaged"])
def test_sector_readback_rejects_bad_manifests(project, tmp_path, monkeypatch, change):
    original = ZipFile.writestr

    def write(archive, name, data):
        if name == "PL/files.json":
            files = json.loads(data)["files"]
            if change == "missing":
                files.pop()
            elif change == "extra":
                files.append({"path": "unexpected.shp", "label": "Extra"})
            else:
                return
            data = json.dumps({"files": files}, ensure_ascii=False, indent=2) + "\n"
        original(archive, name, data)

    monkeypatch.setattr(ZipFile, "writestr", write)
    with pytest.raises(
        CheckFailed, match="ZIP members" if change == "damaged" else "PL/files.json"
    ):
        build_sector_zip(tmp_path / "out.zip", *inputs(project))
