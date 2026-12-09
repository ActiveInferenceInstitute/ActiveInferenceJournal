"""Validate the release-hosted raw layers named by the tracked manifests.

Every raw-layer release has two tracked TSVs:

``data/release-manifest-<tag>.tsv``
    ``asset  bytes  sha256  path`` — one row per uploaded tarball (the asset),
    its digest, and the repository directory it unpacks into (``.`` here).
``data/raw-layers-<tag>.tsv``
    ``layer  asset  bytes  sha256  path`` — one row per member file.

The pinned generators read ``transcript.json``, ``captions/**/*.srt``,
``translations/**/*.srt`` and ``assets/csv/**/*.csv`` directly. This arm checks
that every manifest-listed member is present with the recorded size and SHA-256
before those generators run, and names the restore command when one is missing.

Run it directly to verify without downloading:

    python3 scripts/gate/raw_layers.py --journal .
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path, PurePosixPath

RELEASE_HEADER = ("asset", "bytes", "sha256", "path")
LAYER_HEADER = ("layer", "asset", "bytes", "sha256", "path")
SHA256 = re.compile(r"[0-9a-f]{64}")
SHOWN = 10
FETCH = "scripts/fetch_release_assets.sh raw"


def _rows(path: Path, header: tuple[str, ...]) -> list[tuple[str, ...]]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError(f"{path}: cannot read: {exc}") from None
    lines = text.splitlines()
    if not lines:
        raise ValueError(f"{path}: empty manifest")
    found = tuple(lines[0].split("\t"))
    if found != header:
        raise ValueError(f"{path}: header {found!r}, expected {header!r}")
    rows: list[tuple[str, ...]] = []
    for number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        fields = tuple(line.split("\t"))
        if len(fields) != len(header):
            raise ValueError(f"{path}:{number}: expected {len(header)} columns, got {len(fields)}")
        if not SHA256.fullmatch(fields[-2]):
            raise ValueError(f"{path}:{number}: sha256 {fields[-2]!r} is not 64 lowercase hex digits")
        try:
            size = int(fields[-3])
        except ValueError as exc:
            raise ValueError(f"{path}:{number}: bytes {fields[-3]!r} is not an integer") from exc
        if size < 0:
            raise ValueError(f"{path}:{number}: negative size")
        if not fields[-1] or any("\t" in value or "\n" in value for value in fields):
            raise ValueError(f"{path}:{number}: invalid path or field")
        rows.append(fields)
    return rows


def _safe_path(root: Path, value: str, *, label: str) -> Path:
    candidate = PurePosixPath(value)
    if candidate.is_absolute() or not candidate.parts or ".." in candidate.parts:
        raise ValueError(f"{label}: unsafe path {value!r}")
    return root / candidate


def _digest(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def _release_pairs(journal: Path, tags: list[str]) -> list[tuple[str, Path, Path]]:
    pairs: list[tuple[str, Path, Path]] = []
    for release in sorted((journal / "data").glob("release-manifest-*.tsv")):
        tag = release.name[len("release-manifest-") : -len(".tsv")]
        if tags and tag not in tags:
            continue
        layer = journal / "data" / f"raw-layers-{tag}.tsv"
        if not layer.is_file():
            raise ValueError(f"{release}: missing layer manifest {layer}")
        pairs.append((tag, release, layer))
    if tags:
        found = {tag for tag, _, _ in pairs}
        for tag in tags:
            if tag not in found:
                raise ValueError(f"no data/release-manifest-{tag}.tsv found")
    if not pairs:
        raise ValueError("no data/release-manifest-*.tsv found")
    return pairs


def validate(journal: Path, tags: list[str]) -> list[str]:
    failures: list[str] = []
    for tag, release_path, layer_path in _release_pairs(journal, tags):
        try:
            release_rows = _rows(release_path, RELEASE_HEADER)
            layer_rows = _rows(layer_path, LAYER_HEADER)
        except ValueError as exc:
            failures.append(str(exc))
            continue
        assets = {row[0]: row for row in release_rows}
        if len(assets) != len(release_rows):
            failures.append(f"{release_path}: duplicate asset names")
        if not layer_rows:
            failures.append(f"{layer_path}: no member rows")
        seen: set[str] = set()
        missing: list[str] = []
        mismatched: list[str] = []
        by_layer: dict[str, list[int]] = {}
        for layer, asset, size_text, sha, value in layer_rows:
            if value in seen:
                failures.append(f"{layer_path}: duplicate path {value}")
                continue
            seen.add(value)
            if asset not in assets:
                failures.append(f"{layer_path}: {value} names unknown asset {asset}")
                continue
            dest_root = assets[asset][3]
            try:
                expected = _safe_path(journal, value, label=layer_path.name)
                if dest_root != ".":
                    PurePosixPath(value).relative_to(PurePosixPath(dest_root))
            except ValueError as exc:
                failures.append(str(exc))
                continue
            counts = by_layer.setdefault(layer, [0, 0])
            counts[0] += 1
            if not expected.is_file():
                missing.append(value)
                continue
            size = int(size_text)
            if expected.stat().st_size != size:
                mismatched.append(
                    f"{value}: size {expected.stat().st_size}, expected {size}"
                )
                continue
            digest = _digest(expected)
            if digest != sha:
                mismatched.append(f"{value}: sha256 {digest}, expected {sha}")
                continue
            counts[1] += 1
        summary = ", ".join(
            f"{layer} {ok}/{total}" for layer, (total, ok) in sorted(by_layer.items())
        )
        if missing or mismatched:
            failures.append(
                f"{tag}: {len(missing)} missing, {len(mismatched)} mismatched "
                f"({summary})"
            )
            failures.extend(f"  missing {path}" for path in missing[:SHOWN])
            if len(missing) > SHOWN:
                failures.append(f"  ... and {len(missing) - SHOWN} more missing")
            failures.extend(f"  {problem}" for problem in mismatched[:SHOWN])
            if len(mismatched) > SHOWN:
                failures.append(f"  ... and {len(mismatched) - SHOWN} more mismatched")
        else:
            print(f"gate: raw layers {tag}: {len(layer_rows)} member(s) verified ({summary})")
    return failures


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--journal", type=Path, default=Path("."), help="Journal checkout")
    parser.add_argument("--tag", action="append", default=[], help="validate one release tag (repeatable)")
    args = parser.parse_args(argv)
    journal = args.journal.resolve()
    try:
        failures = validate(journal, args.tag)
    except ValueError as exc:
        failures = [str(exc)]
    if failures:
        print("raw layers: FAIL", file=sys.stderr)
        for message in failures:
            print(message, file=sys.stderr)
        print(f"restore them with: {FETCH}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
