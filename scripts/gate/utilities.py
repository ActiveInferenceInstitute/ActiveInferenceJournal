"""The pinned Journal-Utilities gates shared by the ``fast`` and ``full`` arms.

``fast`` is the derived-index check alone (seconds). ``full`` adds the split
transcript check, the read-only integrity gate, and manifest reconciliation.
Both execute an owned snapshot of the pinned Git objects. An explicit
``--utilities`` source need only contain the commit; its working tree is not run.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path

from common import GateError, ROOT, cache_dir, journal_utilities, log, run


def _session_paths() -> set[str]:
    """Journal paths of the split-session sources the repair check reads."""
    paths: set[str] = set()
    source = ROOT / "data" / "video" / "activeinferenceinstitute"
    for metadata_path in sorted(source.rglob("metadata.json")):
        try:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for session in metadata.get("sessions") or []:
            if isinstance(session, dict):
                name = session.get("session_name")
                if isinstance(name, str) and name:
                    paths.add(f"data/output/{name}.json")
    return paths


def _environment(tree: Path) -> dict[str, str]:
    """Environment that imports the snapshot's ``journal_utilities`` package."""
    environment = dict(os.environ)
    environment["PYTHONPATH"] = os.pathsep.join(
        filter(None, [str(tree / "src"), environment.get("PYTHONPATH")])
    )
    return environment


def _ensure_split_sources(tree: Path, python: str) -> None:
    """Fetch the release-listed split sources that the pinned check reads.

    Journal-Utilities 47b0955 moved its full-detail ``data/output`` JSONs to a
    corpus release and its repair check now fails when a session source is
    release-listed but absent. Fetch only the members this Journal's sessions
    name, caching the one bundle under the gate cache.
    """
    output = tree / "data" / "output"
    manifests = sorted(output.glob("release-manifest-*.tsv"))
    if not manifests:
        return
    release = manifests[-1]
    date = release.name[len("release-manifest-") : -len(".tsv")]
    tag = f"corpus-full-json-{date}"
    inventory = output / f"release-inventory-{date}.tsv"
    if not inventory.is_file():
        return
    listed: set[str] = set()
    for line in inventory.read_text(encoding="utf-8").splitlines()[1:]:
        fields = line.split("\t")
        if len(fields) == 4:
            listed.add(fields[3])
    needed = sorted(
        path for path in _session_paths() if path in listed and not (tree / path).is_file()
    )
    if not needed:
        return
    pattern = "^(?:" + "|".join(re.escape(path) for path in needed) + ")$"
    environment = _environment(tree)
    log(f"split-session sources: fetching {len(needed)} file(s) from {tag}")
    run(
        "split-session corpus",
        [
            python,
            "-B",
            str(tree / "scripts" / "release_assets.py"),
            "fetch",
            "--root",
            str(tree),
            "--manifest",
            str(release),
            "--inventory",
            str(inventory),
            "--tag",
            tag,
            "--release-base",
            "https://github.com/ActiveInferenceInstitute/Journal_Utilities/releases/download",
            "--pattern",
            pattern,
            "--cache-dir",
            str(cache_dir() / f"ju-corpus-{tag}"),
            "--keep",
        ],
        env=environment,
    )
    absent = [path for path in needed if not (tree / path).is_file()]
    if absent:
        raise GateError(f"{len(absent)} split-session source(s) still missing after fetch")


def main(argv: list[str], arm: str) -> int:
    parser = argparse.ArgumentParser(prog=f"./run.sh {arm}", description=__doc__)
    parser.add_argument("--utilities", help="local Git object source containing the Journal-Utilities pin")
    args = parser.parse_args(argv)

    with journal_utilities(args.utilities) as tree:
        scripts = tree / "scripts"
        manifest = tree / "data" / "output" / "channel_videos.json"
        python = "python3"

        run("derived indexes", [python, "-B", str(scripts / "generate_journal_indexes.py"), "--journal", ".", "--check"])
        if arm == "fast":
            return 0

        run(
            "raw layer inventory",
            [python, "-B", str(ROOT / "scripts" / "gate" / "raw_layers.py"), "--journal", "."],
        )
        _ensure_split_sources(tree, python)
        environment = _environment(tree)
        run(
            "split transcript artifacts",
            [python, "-B", str(scripts / "repair_split_transcripts.py"), "--journal", ".", "--utilities", str(tree), "--check"],
            env=environment,
        )
        run(
            "journal integrity",
            [python, "-B", str(scripts / "validate_journal.py"), "--journal", ".", "--manifest", str(manifest)],
        )
        run(
            "manifest reconciliation",
            [python, "-B", str(ROOT / "scripts" / "gate" / "arm_manifest.py"), "--manifest", str(manifest)],
        )
    return 0
