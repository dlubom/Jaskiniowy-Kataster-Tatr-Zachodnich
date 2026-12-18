"""Group the checked per-survey SHP sets without touching the map export."""

from __future__ import annotations

import json
import re
import sqlite3
from collections import defaultdict
from collections.abc import Mapping
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile

from jktz.exports.sector_config import HISTORICAL_ENTRANCES, LABELS
from jktz.gps_catalog import Catalogue, GpsSnapshot, effective_cave_id
from jktz.metadata.identity import SurveyIdentity
from jktz.reporting import CheckFailed

_COMPONENTS = (".shp", ".shx", ".dbf", ".prj")
# Use the same Polish ordering on every runner, including Windows without pl_PL.
_ALPHABET = "aąbcćdeęfghijklłmnńoópqrsśtuvwxyzźż"
_ORDER = str.maketrans(_ALPHABET, "".join(chr(97 + i) for i in range(len(_ALPHABET))))


@dataclass(frozen=True, order=True)
class Sector:
    code: str
    name: str


def _check_best_binding(
    snapshot: GpsSnapshot,
    catalogue: Catalogue,
    oid: str,
    measurement: str | None,
    cave: str | None,
    system: str | None,
) -> None:
    obj = catalogue.objects[oid]
    parent = catalogue.caves[obj.cave_id].system_cave_id if obj.cave_id else None
    if (cave, system) != (obj.cave_id, parent):
        raise CheckFailed(
            f"{snapshot.gpkg_path}: inconsistent best for {oid}: "
            f"cave_id={cave!r}, system_cave_id={system!r}, "
            f"expected cave_id={obj.cave_id!r}, system_cave_id={parent!r}"
        )
    expected = catalogue.best_measurements.get(oid)
    if (
        not isinstance(measurement, str)
        or not re.fullmatch("m-[0-9]{3,}", measurement)
        or measurement != expected
    ):
        raise CheckFailed(
            f"{oid}: expected matching measurement_id (m- followed by at least three digits), "
            f"{snapshot.gpkg_path} best={measurement!r}, {snapshot.csv_path}={expected!r}"
        )


def _read_sector(
    path: Path,
    oid: str,
    code: object,
    name: object,
    first_names: dict[str, tuple[str, str]],
) -> Sector:
    if not isinstance(code, str) or not re.fullmatch("[A-Z]{2,3}", code):
        raise CheckFailed(f"{path}: best: invalid sector_code for {oid}: {code!r}")
    if not isinstance(name, str) or not name.strip():
        raise CheckFailed(
            f"{path}: best: missing sector_name for {oid} (sector_code={code}), got {name!r}"
        )
    first_oid, first_name = first_names.setdefault(code, (oid, name))
    if name != first_name:
        raise CheckFailed(
            f"{path}: best: conflicting sector_name for sector_code={code}: "
            f"{first_oid}={first_name!r}, {oid}={name!r}"
        )
    return Sector(code, name)


def _best(snapshot: GpsSnapshot, catalogue: Catalogue) -> dict[str, Sector]:
    uri = snapshot.gpkg_path.resolve().as_uri() + "?mode=ro&immutable=1"
    result = {}
    first_names: dict[str, tuple[str, str]] = {}
    try:
        with closing(sqlite3.connect(uri, uri=True)) as db:
            rows = db.execute(
                "SELECT object_id, measurement_id, cave_id, system_cave_id, "
                "sector_code, sector_name FROM best ORDER BY object_id"
            )
            for oid, measurement, cave, system, code, name in rows:
                if oid not in catalogue.objects:
                    raise CheckFailed(
                        f"{snapshot.gpkg_path}: best: unknown object_id {oid!r}, "
                        "expected a matching objects.object_id"
                    )
                if oid in result:
                    raise CheckFailed(
                        f"{snapshot.gpkg_path}: best: duplicate object_id {oid!r}, "
                        "expected one Best row per object"
                    )
                _check_best_binding(snapshot, catalogue, oid, measurement, cave, system)
                result[oid] = _read_sector(snapshot.gpkg_path, oid, code, name, first_names)
    except sqlite3.Error as exc:
        raise CheckFailed(
            f"{snapshot.tag}: expected {snapshot.gpkg_path} best.sector_code, "
            f"best.sector_name and best.measurement_id: {exc}"
        ) from exc
    if missing := catalogue.best_measurements.keys() - result.keys():
        raise CheckFailed(
            f"{snapshot.gpkg_path}: missing best rows for {sorted(missing)} "
            f"from {snapshot.csv_path}"
        )
    return result


def _survey_caves(
    identities: Mapping[Path, SurveyIdentity], terminals: Mapping[str, str]
) -> dict[str, str]:
    """Use only the underground bindings checked against KOT and compiled entrances."""
    caves = {}
    for survey in identities.values():
        if survey.kind != "underground":
            continue
        for ref in survey.object_refs:
            prefix = ref.station_id.lstrip(":").partition(":")[0]
            terminal = terminals.get(ref.object_id)
            if terminal is None or terminal != survey.cave_id:
                raise CheckFailed(f"{prefix}.shp: {ref.object_id} does not match {survey.cave_id}")
            if caves.setdefault(prefix, terminal) != terminal:
                raise CheckFailed(f"{prefix}.shp: conflicting underground CAVE_ID values")
    return caves


def _choose(cave: str, entrances: dict[str, Sector]) -> Sector:
    if cave in HISTORICAL_ENTRANCES:
        oid = HISTORICAL_ENTRANCES[cave]
        if oid not in entrances:
            raise CheckFailed(f"{cave}: historical entrance {oid} is not a member of this system")
        return entrances[oid]
    sectors = set(entrances.values())
    if len(sectors) != 1:
        choices = ", ".join(f"{oid}={s.code}" for oid, s in sorted(entrances.items()))
        raise CheckFailed(
            f"{cave}: {choices}. Add the earliest documented entrance and source "
            "to HISTORICAL_ENTRANCES in sector_config.py"
        )
    return sectors.pop()


def assignments(
    directory: Path,
    identities: Mapping[Path, SurveyIdentity],
    catalogue: Catalogue,
    snapshot: GpsSnapshot,
) -> dict[str, Sector]:
    terminals = {
        obj.object_id: effective_cave_id(obj.cave_id, catalogue)
        for obj in catalogue.objects.values()
        if obj.cave_id is not None
    }
    caves = _survey_caves(identities, terminals)
    stems = {p.stem for p in directory.glob("*.shp")}
    if not stems or stems != caves.keys():
        raise CheckFailed(
            f"SHP/underground OBJECT_REF mismatch: missing SHP {sorted(caves.keys() - stems)}, "
            f"missing references {sorted(stems - caves.keys())}"
        )
    missing = sorted(stem for stem in stems if not LABELS.get(stem, "").strip())
    if missing:
        raise CheckFailed(f"Missing LABELS in sector_config.py: {missing}")

    best = _best(snapshot, catalogue)
    # Include other known entrances even when no JKTZ traverse reaches them yet.
    members: dict[str, dict[str, Sector]] = {c: {} for c in caves.values()}
    for oid, terminal in terminals.items():
        if terminal in members:
            if oid not in best:
                raise CheckFailed(
                    f"{snapshot.gpkg_path}: missing best row for object_id {oid} "
                    f"(terminal CAVE_ID {terminal}), also absent from {snapshot.csv_path}"
                )
            members[terminal][oid] = best[oid]
    chosen = {c: _choose(c, objects) for c, objects in members.items()}
    return {stem: chosen[caves[stem]] for stem in sorted(stems)}


def _archive_contents(directory: Path, mapping: Mapping[str, Sector]) -> dict[str, Path | bytes]:
    groups = defaultdict(list)
    for stem, sector in mapping.items():
        groups[sector].append(stem)
    contents: dict[str, Path | bytes] = {}
    for sector, stems in sorted(groups.items()):
        print(f"{sector.code} — {sector.name}: {len(stems)}")
        files = []
        for stem in sorted(stems, key=lambda s: (LABELS[s].casefold().translate(_ORDER), s)):
            files.append({"path": f"{stem}.shp", "label": LABELS[stem]})
            for ext in _COMPONENTS:
                source = directory / (stem + ext)
                if not source.is_file():
                    raise CheckFailed(f"Missing shapefile component: {source}")
                contents[f"{sector.code}/{source.name}"] = source
        manifest = json.dumps({"files": files}, ensure_ascii=False, indent=2)
        contents[f"{sector.code}/files.json"] = (manifest + "\n").encode("utf-8")
    return contents


def build_sector_zip(
    target: Path,
    directory: Path,
    identities: Mapping[Path, SurveyIdentity],
    catalogue: Catalogue,
    snapshot: GpsSnapshot,
) -> None:
    """Write into validation staging, then read back the exact inventory and bytes."""
    mapping = assignments(directory, identities, catalogue, snapshot)
    contents = _archive_contents(directory, mapping)
    with ZipFile(target, "x", compression=ZIP_DEFLATED) as archive:
        for name, source in contents.items():
            if isinstance(source, Path):
                archive.write(source, name)
            else:
                archive.writestr(name, source)
    try:
        with ZipFile(target) as archive:
            if sorted(archive.namelist()) != sorted(contents):
                raise CheckFailed(f"{target}: missing, duplicate or unexpected ZIP members")
            for name, source in contents.items():
                if archive.read(name) != (
                    source.read_bytes() if isinstance(source, Path) else source
                ):
                    raise CheckFailed(f"{target}: content mismatch for {name}")
    except BadZipFile as exc:
        raise CheckFailed(f"{target}: {exc}") from exc
