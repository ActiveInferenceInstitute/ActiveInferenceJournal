"""Replay immutable Journal readers without executing a consumer's working copy."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "docs/workflows/identity-profiles.json"
# Anchor the reviewed pairs independently of any consumer's local digest block.
MANIFEST_SHA256 = "44aafdb95821d3614c8c04b880c644ca48f76729ed82e46eae40971146f64843"
SCHEMA = "docs/workflows/record-identity.schema.json"
CHECKER = "scripts/gate/identity.py"
SELFTEST = "scripts/gate/identity_selftest.py"
SUFFIXES = ("00", "01", "99", "100", "001")
PROBES = (*SUFFIXES, "wrong-part", "stale-index", "stale-transcript")


class Unavailable(Exception):
    """The producer object cannot be read locally."""


class Mismatch(Exception):
    """A digest does not identify the expected artifact."""


def profiles() -> dict:
    raw = MANIFEST.read_bytes()
    if hashlib.sha256(raw).hexdigest() != MANIFEST_SHA256:
        raise Mismatch("profile manifest differs from the reviewed manifest")
    return json.loads(raw)["profiles"]


def verify_copy(root: Path, profile: dict, *, require_selftest: bool = False) -> None:
    """Check the whole selected tuple. Some digest-only readers omit selftests."""
    for path in (SCHEMA, CHECKER, SELFTEST):
        file = root / path
        if (
            path == SELFTEST
            and not require_selftest
            and not file.exists()
            and not file.is_symlink()
        ):
            continue
        if file.is_symlink() or not file.is_file():
            raise Mismatch(f"missing or linked copy of {path}")
        if hashlib.sha256(file.read_bytes()).hexdigest() != profile["sha256"][path]:
            raise Mismatch(f"unexpected {path} for {profile['producer']}")


def snapshot(repo: Path, root: Path, profile: dict) -> None:
    """Read only the reviewed paths and commits, without replacement objects or downloads."""
    for path, expected in profile["sha256"].items():
        obj = f"{profile['producer']}:{path}"
        try:
            proc = subprocess.run(
                [
                    "git",
                    "--no-replace-objects",
                    "--no-lazy-fetch",
                    "-C",
                    str(repo),
                    "cat-file",
                    "blob",
                    obj,
                ],
                capture_output=True,
                env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
                timeout=30,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise Unavailable(f"producer object unavailable {obj}") from exc
        if proc.returncode:
            raise Unavailable(f"cannot read producer object {obj}")
        if hashlib.sha256(proc.stdout).hexdigest() != expected:
            raise Mismatch(f"unexpected producer digest for {obj}")
        dest = root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(proc.stdout)


def fixture(root: Path, probe: str) -> None:
    relative = "data/video/source/Series/2024/Item"
    item = root / relative
    item.mkdir(parents=True, exist_ok=True)
    video = "abcdefghijk"
    other = "lmnopqrstuv"
    session_video = other if probe == "wrong-part" else video
    suffix = probe if probe in SUFFIXES else "01"
    metadata = {
        "series": "Series",
        "item": "Item",
        "source": "youtube",
        "channel": "source",
        "category": None,
        "episode": None,
        "parts": [
            {
                "video_id": video,
                "url": f"https://www.youtube.com/watch?v={video}",
                "title": "Sample",
            }
        ],
        "sessions": [{"session_name": f"{session_video}_sess{suffix}"}],
    }
    record = {
        "path": relative,
        "series": "Series",
        "item": "Item",
        "parts": [other if probe == "stale-index" else video],
        "has_transcript": probe != "stale-transcript",
    }
    (item / "metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    (item / "transcript.txt").write_text("Sample transcript.\n", encoding="utf-8")
    (root / "INDEX.json").write_text(json.dumps({"items": [record]}), encoding="utf-8")


def replay(root: Path, profile: dict) -> dict:
    verify_copy(root, profile, require_selftest=True)
    schema = json.loads((root / SCHEMA).read_bytes())
    pattern = re.compile(schema["x-identity"]["patterns"]["session_id"])
    regex = [x for x in SUFFIXES if pattern.fullmatch("abcdefghijk_sess" + x)]
    if (
        schema["schema_version"] != profile["schema_version"]
        or regex != profile["regex_accepts"]
    ):
        raise ValueError("unexpected schema acceptance")
    accepted = []
    for case in PROBES:
        fixture(root, case)
        run = subprocess.run(
            [sys.executable, "-IB", CHECKER, "--corpus", "."],
            cwd=root,
            text=True,
            capture_output=True,
            timeout=20,
            check=False,
        )
        if run.returncode == 0 and "1 records, 1 parts" in run.stdout:
            accepted.append(case)
            continue
        expected = {
            "wrong-part": "does not belong to a record part",
            "stale-index": "INDEX `parts` disagrees",
            "stale-transcript": "INDEX `has_transcript`",
        }.get(case, "does not match session_id")
        if (
            run.returncode != 1
            or "identity: FAIL" not in run.stderr
            or expected not in run.stderr
        ):
            raise ValueError(
                f"unexpected checker result for {case}: {run.stderr or run.stdout}"
            )
    if accepted != profile["corpus_accepts"]:
        raise ValueError(f"unexpected corpus acceptance {accepted}")
    return {"regex_accepts": regex, "corpus_accepts": accepted}


def check_mixed(root: Path, registry: dict) -> list[str]:
    """Recompute local digests after replacing each artifact with its opposite."""
    rejected = []
    for name, other in (("legacy", "projected"), ("projected", "legacy")):
        for swap in (SCHEMA, CHECKER, SELFTEST):
            mixed = root / "mixed"
            lines = []
            for path in (SCHEMA, CHECKER, SELFTEST):
                src = root / (other if swap == path else name) / path
                dest = mixed / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                data = src.read_bytes()
                dest.write_bytes(data)
                lines.append(f"{dest.name}  {hashlib.sha256(data).hexdigest()}")
            contract = mixed / "docs/workflows/publishing.md"
            contract.write_text("\n".join(lines) + "\n", encoding="utf-8")
            # Only the two previously digest-verified producer scripts run here.
            run = subprocess.run(
                [sys.executable, "-IB", CHECKER, "--verify-copy", swap],
                cwd=mixed,
                text=True,
                capture_output=True,
                timeout=20,
                check=False,
            )
            if run.returncode or "matches publishing.md" not in run.stdout:
                raise ValueError(f"expected recomputed local digest to pass for {swap}")
            try:
                verify_copy(mixed, registry[name])
            except Mismatch:
                rejected.append(f"{name} with {other} {Path(swap).name}")
            else:
                raise ValueError(
                    f"admitted mixed profile for {name} with {other} {swap}"
                )
    return rejected


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument(
        "--producer", type=Path, default=ROOT, help="local Journal Git checkout"
    )
    source.add_argument(
        "--copy", type=Path, help="digest-only mode, no Git history or corpus"
    )
    parser.add_argument("--profile", choices=("legacy", "projected"))
    args = parser.parse_args()
    if bool(args.copy) != bool(args.profile):
        parser.error("--copy and --profile must be supplied together")
    try:
        registry = profiles()
        if args.copy:
            verify_copy(args.copy, registry[args.profile])
            print(f"copy matches {args.profile}, corpus unchecked")
            return 0
        results = {}
        with tempfile.TemporaryDirectory(prefix="journal-profiles-") as tmp:
            for name, profile in registry.items():
                root = Path(tmp) / name
                snapshot(args.producer, root, profile)
                results[name] = replay(root, profile)
            results["mixed_rejected"] = check_mixed(Path(tmp), registry)
        print(json.dumps(results, indent=2, sort_keys=True))
        return 0
    except Unavailable as exc:
        print(f"producer unavailable: {exc}", file=sys.stderr)
        return 3
    except Mismatch as exc:
        print(f"profile mismatch: {exc}", file=sys.stderr)
        return 4
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"replay failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
