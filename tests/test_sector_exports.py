from __future__ import annotations

import json
from pathlib import Path
from zipfile import ZipFile

import pytest
from test_gps_catalog import update_database, write_manifest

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
        "object_id,cave_id,system_cave_id,measurement_id\n"
        "O-0219,C-0001,,m-001\nO-0220,C-0002,,m-001\n"
        "O-0745,C-0648,C-0295,m-002\nO-0793,C-0020,C-0295,m-001\n",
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
            (1, 'O-0219', NULL, 'C-0001', 'jaskinia_otwor'),
            (2, 'O-0220', NULL, 'C-0002', 'jaskinia_otwor'),
            (3, 'O-0745', NULL, 'C-0648', 'jaskinia_otwor'),
            (4, 'O-0793', NULL, 'C-0020', 'jaskinia_otwor');
        CREATE TABLE best (
            object_id, cave_id, system_cave_id, measurement_id, sector_code, sector_name
        );
        INSERT INTO best VALUES
            ('O-0219', 'C-0001', NULL, 'm-001', 'PL', 'Polska poza sektorami'),
            ('O-0220', 'C-0002', NULL, 'm-001', 'SK', 'Słowacja poza sektorami'),
            ('O-0793', 'C-0020', 'C-0295', 'm-001', 'MTW', 'Miętusia'),
            ('O-0745', 'C-0648', 'C-0295', 'm-002', 'MLZ', 'Mała Łąka');
        """,
    )
    ids = {
        Path("A.SRV"): survey("ZbojnickaTurnia", "C-0001", "O-0219"),
        Path("B.SRV"): survey("Biala", "C-0001", "O-0219"),
        Path("C.SRV"): survey("Psia", "C-0002", "O-0220"),
        Path("D.SRV"): survey("WielkaSniezna", "C-0295", "O-0793"),
        Path("E.SRV"): SurveyIdentity("surface", None, (ObjectRef("Psia:2", "O-0219"),)),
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
    (tmp_path / "README.md").write_bytes((Path(__file__).parents[1] / "README.md").read_bytes())
    with ZipFile(build_release_zip("test", root=tmp_path)) as main:
        assert target.name not in main.namelist()
        assert "doc/EKSPORT_SEKTOROW.md" not in main.namelist()
        assert (
            b"](https://github.com/dlubom/Jaskiniowy-Kataster-Tatr-Zachodnich/"
            b"blob/master/doc/EKSPORT_SEKTOROW.md)" in main.read("README.md")
        )
        # jktz-mapa scans this prefix recursively.
        assert sorted(n for n in main.namelist() if n.startswith("exports/caves/")) == sorted(
            "exports/caves/" + n for n in before
        )


def test_representative_tracks_best_even_without_a_traverse_to_that_entrance(project):
    update_database(project[2], "UPDATE best SET sector_code='KSZ' WHERE object_id='O-0745';")
    assert assignments(*inputs(project))["WielkaSniezna"].code == "KSZ"


def test_historical_entrance_must_use_the_same_best_measurement(project):
    gps = project[2]
    csv = gps / "best-measurements.csv"
    csv.write_bytes(csv.read_bytes().replace(b"m-002", b"m-001"))
    write_manifest(gps)
    with pytest.raises(CheckFailed) as exc:
        assignments(*inputs(project))
    for detail in ("katalog.gpkg", csv.name, "O-0745", "measurement_id", "m-002", "m-001"):
        assert detail in str(exc.value)


@pytest.mark.parametrize("both", [True, False])
def test_missing_historical_measurement_fails(project, both):
    gps = project[2]
    csv = gps / "best-measurements.csv"
    rows = csv.read_text(encoding="utf-8").splitlines(keepends=True)
    rows.remove("O-0745,C-0648,C-0295,m-002\n")
    csv.write_text("".join(rows), encoding="utf-8")
    if both:
        update_database(gps, "DELETE FROM best WHERE object_id='O-0745'")
    else:
        write_manifest(gps)
    with pytest.raises(CheckFailed, match="O-0745") as exc:
        assignments(*inputs(project))
    for detail in (str(gps / "katalog.gpkg"), str(csv)):
        assert detail in str(exc.value)
    if both:
        assert "C-0295" in str(exc.value)


@pytest.mark.parametrize("value", ["", "invalid"])
def test_even_matching_invalid_measurements_fail(project, value):
    gps = project[2]
    csv = gps / "best-measurements.csv"
    csv.write_bytes(csv.read_bytes().replace(b"m-002", value.encode()))
    update_database(gps, f"UPDATE best SET measurement_id='{value}' WHERE object_id='O-0745'")
    with pytest.raises(CheckFailed, match="measurement_id"):
        assignments(*inputs(project))


@pytest.mark.parametrize("column", ["unused", "measurement_id,measurement_id"])
def test_sector_export_requires_one_measurement_column(project, column):
    gps = project[2]
    csv = gps / "best-measurements.csv"
    csv.write_bytes(csv.read_bytes().replace(b"measurement_id", column.encode()))
    write_manifest(gps)
    with pytest.raises((CheckFailed, ValueError), match="measurement_id"):
        assignments(*inputs(project))


def test_inconsistent_best_reports_actual_and_expected_links(project):
    update_database(
        project[2],
        "UPDATE best SET cave_id='C-0002',system_cave_id='C-0001' WHERE object_id='O-0745'",
    )
    with pytest.raises(CheckFailed) as exc:
        assignments(*inputs(project))
    for detail in (
        str(project[2] / "katalog.gpkg"),
        "O-0745",
        "cave_id",
        "system_cave_id",
        "C-0002",
        "C-0001",
        "expected",
        "C-0648",
        "C-0295",
    ):
        assert detail in str(exc.value)


def test_sector_conflict_identifies_both_entrances_and_both_names(project):
    gps = project[2]
    update_database(gps, "UPDATE best SET sector_code='MTW' WHERE object_id='O-0745'")
    with pytest.raises(CheckFailed, match="conflicting sector_name") as exc:
        assignments(*inputs(project))
    message = str(exc.value)
    assert str(gps / "katalog.gpkg") in message
    assert "MTW" in message
    assert "O-0745='Mała Łąka'" in message
    assert "O-0793='Miętusia'" in message


@pytest.mark.parametrize(
    ("statement", "reason", "oid"),
    [
        (
            "UPDATE best SET object_id='O-9999' WHERE object_id='O-0220'",
            "unknown object_id",
            "O-9999",
        ),
        (
            "INSERT INTO best SELECT * FROM best WHERE object_id='O-0220'",
            "duplicate object_id",
            "O-0220",
        ),
        (
            "UPDATE best SET sector_name=NULL WHERE object_id='O-0220'",
            "missing sector_name",
            "O-0220",
        ),
        (
            "UPDATE best SET sector_name='  ' WHERE object_id='O-0220'",
            "missing sector_name",
            "O-0220",
        ),
        (
            "UPDATE best SET sector_code='!' WHERE object_id='O-0220'",
            "invalid sector_code",
            "O-0220",
        ),
    ],
)
def test_sector_errors_report_the_file_and_specific_cause(project, statement, reason, oid):
    gps = project[2]
    update_database(gps, statement)
    with pytest.raises(CheckFailed) as exc:
        assignments(*inputs(project))
    message = str(exc.value)
    for detail in (str(gps / "katalog.gpkg"), "best", oid, reason):
        assert detail in message
    if "sector_name" in reason:
        assert "SK" in message and "conflicting" not in message


def test_add_cave_instructions_validate_sector_decisions_on_the_same_snapshot():
    root = Path(__file__).parents[1]
    skill = (root / ".agents/skills/add-cave/SKILL.md").read_text(encoding="utf-8")
    commands = [s.split() for s in skill.splitlines() if s.startswith("uv run jktz-validate ")]
    assert commands
    for command in commands:
        assert "--sectors" in command
        assert command[command.index("--gps-snapshot") + 1] == "logs/gps-snapshot"
    for requirement in ("LABELS", "HISTORICAL_ENTRANCES", "doc/EKSPORT_SEKTOROW.md"):
        assert requirement in skill


def test_new_multi_sector_cave_needs_an_entrance_decision(project):
    gps = project[2]
    with (gps / "best-measurements.csv").open("a", encoding="utf-8") as csv:
        csv.write("O-9996,C-0001,,m-001\n")
    update_database(
        gps,
        "UPDATE best SET sector_code='KSW',sector_name='New' WHERE object_id='O-0219';"
        "INSERT INTO objects VALUES(5,'O-9996',NULL,'C-0001','jaskinia_otwor');"
        "INSERT INTO best VALUES ('O-9996','C-0001',NULL,'m-001','PL','Polska');",
    )
    with pytest.raises(CheckFailed, match="C-0001.*HISTORICAL_ENTRANCES"):
        assignments(*inputs(project))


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
        ("DELETE FROM best WHERE object_id='O-0220'", "O-0220"),
        ("UPDATE best SET measurement_id=NULL", "measurement_id"),
    ],
)
def test_bad_catalogue_fails_closed(project, sql, reason):
    update_database(project[2], sql)
    with pytest.raises(CheckFailed, match=reason):
        assignments(*inputs(project))


def test_wrong_historical_member(project, monkeypatch):
    monkeypatch.setitem(HISTORICAL_ENTRANCES, "C-0295", "O-0220")
    with pytest.raises(CheckFailed, match="O-0220"):
        assignments(*inputs(project))


def test_missing_or_conflicting_binding(project, monkeypatch):
    directory, ids, _ = project
    monkeypatch.delitem(LABELS, "Psia")
    with pytest.raises(CheckFailed, match="LABELS.*Psia"):
        assignments(*inputs(project))
    ids[Path("F.SRV")] = survey("Psia", "C-0001", "O-0219")
    with pytest.raises(CheckFailed, match="conflicting"):
        assignments(*inputs(project))
    ids[Path("F.SRV")] = survey("Psia", "C-0001", "O-0220")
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
        ("C-0078", "O-0593"),
        ("C-0295", "O-0745"),
        ("C-1049", "O-0870"),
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
