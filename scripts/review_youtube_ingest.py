#!/usr/bin/env python3
"""Prepare a public ingest worklist or reconcile publication timestamps offline."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from datetime import date, datetime
from pathlib import Path


CHANNEL_ID = "UCbPq2w41ZaJSWtpCq4BE6Dg"
VIDEO_ID = re.compile(r"[A-Za-z0-9_-]{11}")
WATCH_URL_PREFIX = "https://www.youtube.com/watch?v="
JOURNAL_SOURCE = ("data", "video", "activeinferenceinstitute")
PUBLICATION_SOURCE = "snippet.publishedAt"
PUBLICATION_TIMESTAMP = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
    r"(?:\.[0-9]{1,6})?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])"
)
PUBLIC_STATE = {
    "privacy_status": "public",
    "upload_status": "processed",
    "broadcast_status": "none",
    "publication_state": "published",
}


def _index_items(index: object) -> list[dict]:
    items = index.get("items") if isinstance(index, dict) else None
    if not isinstance(items, list) or not items:
        raise ValueError("INDEX.json must contain a nonempty items list")
    for position, item in enumerate(items, 1):
        parts = item.get("parts") if isinstance(item, dict) else None
        if not isinstance(parts, list) or any(
            not isinstance(video_id, str) or VIDEO_ID.fullmatch(video_id) is None
            for video_id in parts
        ):
            raise ValueError(f"INDEX.json item {position} has invalid video IDs")
    if not any(item["parts"] for item in items):
        raise ValueError("INDEX.json contains no video IDs")
    return items


def index_video_ids(index: object) -> set[str]:
    return {video_id for item in _index_items(index) for video_id in item["parts"]}


def timestamp(value: object, field: str) -> str:
    if isinstance(value, str):
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            pass
        else:
            if parsed.utcoffset() is not None:
                return value
    raise ValueError(f"{field} must be an ISO 8601 timestamp with an offset")


def _public_row(entry: object, position: int) -> dict:
    label = f"worklist row {position}"
    if not isinstance(entry, dict):
        raise ValueError(f"{label} must be an object")
    if entry.get("is_scheduled") is not False or any(
        entry.get(field) != value for field, value in PUBLIC_STATE.items()
    ):
        raise ValueError(f"{label} must be a completed public video")
    video_id = entry.get("video_id")
    if not isinstance(video_id, str) or VIDEO_ID.fullmatch(video_id) is None:
        raise ValueError(f"{label} has an invalid video ID")
    return entry


def public_entry(entry: object, position: int) -> dict:
    label = f"worklist row {position}"
    entry = _public_row(entry, position)
    video_id = entry["video_id"]
    title = entry.get("title")
    if not isinstance(title, str) or not title.strip():
        raise ValueError(f"{label} has no title")
    duration = entry.get("duration_seconds")
    if duration is not None and (type(duration) is not int or duration < 0):
        raise ValueError(f"{label} has an invalid duration")
    published_at = entry.get("published_at", "")
    if published_at != "":
        published_at = timestamp(published_at, f"{label} published_at")
    reviewed = {
        "video_id": video_id,
        "title": title,
        "published_at": published_at,
        "duration_seconds": duration,
        **PUBLIC_STATE,
        "description": "",
        "published_date": published_at[:10],
        "is_scheduled": False,
        "url": f"{WATCH_URL_PREFIX}{video_id}",
    }
    if "playlist_titles" in entry:
        playlist_titles = entry["playlist_titles"]
        if not isinstance(playlist_titles, list) or any(
            not isinstance(title, str) or not title.strip() for title in playlist_titles
        ):
            raise ValueError(f"{label} playlist_titles must be a list of nonempty strings")
        reviewed["playlist_titles"] = playlist_titles.copy()
    return reviewed


def _validated_worklist(worklist: object) -> dict:
    if not isinstance(worklist, dict) or worklist.get("channel_id") != CHANNEL_ID:
        raise ValueError("worklist must identify the Institute YouTube channel")
    timestamp(worklist.get("generated_at"), "worklist generated_at")
    rows = worklist.get("new_videos")
    if not isinstance(rows, list):
        raise ValueError("worklist new_videos must be a list")
    count = worklist.get("new_video_count")
    channel_count = worklist.get("channel_video_count")
    if type(count) is not int or count != len(rows):
        raise ValueError("worklist new_video_count differs from the row count")
    if type(channel_count) is not int or channel_count < count:
        raise ValueError("worklist channel_video_count must cover its rows")
    return worklist


def review_worklist(worklist: object, indexed: set[str]) -> dict:
    worklist = _validated_worklist(worklist)
    seen: set[str] = set()
    new_videos: list[dict] = []
    for position, row in enumerate(worklist["new_videos"], 1):
        video = public_entry(row, position)
        video_id = video["video_id"]
        if video_id in seen:
            raise ValueError(f"worklist row {position} duplicates a video ID")
        seen.add(video_id)
        if video_id not in indexed:
            new_videos.append(video)
    return {
        "channel_id": CHANNEL_ID,
        "generated_at": worklist["generated_at"],
        "index_video_count": len(indexed),
        "channel_video_count": worklist["channel_video_count"],
        "new_video_count": len(new_videos),
        "new_videos": new_videos,
    }


def _publication(row: dict, label: str, findings: list[str]) -> datetime | None:
    value = row.get("published_at")
    if value is None or (isinstance(value, str) and not value.strip()):
        findings.append(f"{label}_publication_missing")
        return None
    if isinstance(value, str) and PUBLICATION_TIMESTAMP.fullmatch(value):
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            pass
    findings.append(f"{label}_publication_invalid")
    return None


def _archive_record(root: Path, item: dict) -> tuple[dict, dict | None]:
    relative = item.get("path")
    components = relative.split("/") if isinstance(relative, str) else []
    if (
        tuple(components[:3]) != JOURNAL_SOURCE
        or len(components) < 5
        or any(part in {"", ".", ".."} or "\\" in part or "\0" in part for part in components)
    ):
        return {"finding": "index_path_invalid"}, None

    path = root.joinpath(*components, "metadata.json")
    evidence = {"path": path.relative_to(root).as_posix()}
    try:
        if path.resolve() != path or not path.is_file():
            return {**evidence, "finding": "journal_metadata_unavailable"}, None
        metadata = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, RuntimeError, ValueError):
        return {**evidence, "finding": "journal_metadata_unavailable"}, None

    parts = metadata.get("parts") if isinstance(metadata, dict) else None
    if (
        not isinstance(parts, list)
        or any(not isinstance(part, dict) for part in parts)
        or item["parts"] != [part.get("video_id") for part in parts]
    ):
        return {**evidence, "finding": "index_metadata_video_ids_disagree"}, None
    return evidence, metadata


def _archive_dates(metadata: dict, part_index: int) -> dict:
    part = metadata["parts"][part_index]
    dates = {}
    for field, value in (
        ("date", metadata.get("date")),
        (f"parts[{part_index}].date", part.get("date")),
        (f"parts[{part_index}].upload_date", part.get("upload_date")),
    ):
        if not isinstance(value, str):
            continue
        try:
            parsed = date.fromisoformat(value)
        except ValueError:
            continue
        iso_date = parsed.isoformat()
        if value == iso_date or value == iso_date.replace("-", ""):
            dates[field] = value
    return dates


def _publication_report(root: Path, index: object, worklist: object, candidates: object) -> dict:
    reviewed = {}
    for position, row in enumerate(_validated_worklist(worklist)["new_videos"], 1):
        video_id = _public_row(row, position)["video_id"]
        if video_id in reviewed:
            raise ValueError(f"worklist row {position} duplicates a video ID")
        reviewed[video_id] = row

    if not isinstance(candidates, list):
        raise ValueError("website candidates must be a JSON array")
    by_id: dict[str, list[tuple[int, dict]]] = {}
    unmatched = []
    for position, row in enumerate(candidates, 1):
        video_id = row.get("video_id") if isinstance(row, dict) else None
        if not isinstance(video_id, str) or not VIDEO_ID.fullmatch(video_id):
            unmatched.append({"row": position, "finding": "candidate_video_id_invalid"})
        elif video_id not in reviewed:
            unmatched.append({"row": position, "finding": "candidate_video_id_not_reviewed"})
        else:
            by_id.setdefault(video_id, []).append((position, row))

    journal_records: dict[str, list[dict]] = {}
    for position, item in enumerate(_index_items(index), 1):
        matched_parts = {
            video_id: part_index for part_index, video_id in enumerate(item["parts"])
            if video_id in reviewed
        }
        if not matched_parts:
            continue
        evidence, metadata = _archive_record(root, item)
        for video_id, part_index in matched_parts.items():
            record = {"index_row": position, **evidence}
            if metadata is not None:
                if item["parts"].count(video_id) != 1:
                    record["finding"] = "journal_video_id_repeated_in_item"
                elif metadata["parts"][part_index].get("url") != f"{WATCH_URL_PREFIX}{video_id}":
                    record["finding"] = "journal_video_url_mismatch"
                else:
                    record["archive_dates"] = _archive_dates(metadata, part_index)
            journal_records.setdefault(video_id, []).append(record)

    records = []
    for video_id, row in reviewed.items():
        findings: list[str] = []
        archive = journal_records.get(video_id, [])
        if not archive:
            findings.append("video_id_not_in_index")
        elif any("finding" in record for record in archive):
            findings.append("index_record_unverified")

        reviewed_time = _publication(row, "reviewed", findings)
        evidence = {
            "video_id": video_id,
            "archive": archive,
            "reviewed_publication": (
                {"published_at": row["published_at"], "source_field": "new_videos[].published_at"}
                if reviewed_time is not None else None
            ),
        }
        matches = by_id.get(video_id, [])
        if not matches:
            findings.append("candidate_missing")
        elif len(matches) > 1:
            findings.append("candidate_video_id_repeated")
            evidence["candidate_rows"] = [position for position, _ in matches]
        else:
            position, candidate = matches[0]
            source = candidate.get("source_field")
            if source is None or (isinstance(source, str) and not source.strip()):
                findings.append("candidate_provenance_missing")
            elif source != PUBLICATION_SOURCE:
                findings.append("candidate_provenance_unsupported")
            candidate_time = _publication(candidate, "candidate", findings)
            if reviewed_time is not None and candidate_time is not None:
                if reviewed_time != candidate_time:
                    findings.append("publication_timestamps_disagree")
            evidence["candidate_publication"] = {
                "row": position,
                "source_field": PUBLICATION_SOURCE if source == PUBLICATION_SOURCE else None,
                "published_at": candidate["published_at"] if candidate_time is not None else None,
            }
        evidence["status"] = "unresolved" if findings else "matched"
        evidence["findings"] = findings
        records.append(evidence)
    return {"records": records, "unmatched_candidates": unmatched}


def write_atomically(output: Path, report: dict) -> None:
    if output.is_symlink():
        raise ValueError("output must be a regular file path")
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=output.parent, delete=False
        ) as stream:
            temporary = Path(stream.name)
            json.dump(report, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
        os.replace(temporary, output)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--journal", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--worklist", type=Path, required=True, help="reviewed public worklist JSON")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="prepare a scaffold-preview worklist")
    mode.add_argument(
        "--website-candidates", type=Path,
        help="audit website issue 61 from a local JSON array of {video_id, published_at, "
        "source_field} rows; publication evidence must name snippet.publishedAt",
    )
    parser.epilog = (
        "Website audit: keep the JSON report on approved storage. Use a worklist containing "
        "the reviewed IDs, including any now in INDEX.json. Matched means timestamp evidence "
        "agrees, not permission to publish. Journal dates are context only; no thumbnails "
        "are inferred. Check record identity with ./run.sh identity and derived-index "
        "freshness separately with ./run.sh fast."
    )
    args = parser.parse_args(argv)

    index_path = args.journal / "INDEX.json"
    try:
        if args.website_candidates is not None:
            root = args.journal.resolve()
            index_path = root / "INDEX.json"
            if index_path.resolve() != index_path or not index_path.is_file():
                raise ValueError("expected a regular Journal INDEX.json")
            report = _publication_report(
                root,
                json.loads(index_path.read_text(encoding="utf-8")),
                json.loads(args.worklist.read_text(encoding="utf-8")),
                json.loads(args.website_candidates.read_text(encoding="utf-8")),
            )
            print(json.dumps(report, indent=2))
            return 0
        if args.output.resolve() in {args.worklist.resolve(), index_path.resolve()}:
            raise ValueError("output must be separate from the worklist and INDEX.json")
        indexed = index_video_ids(json.loads(index_path.read_text(encoding="utf-8")))
        report = review_worklist(json.loads(args.worklist.read_text(encoding="utf-8")), indexed)
        write_atomically(args.output, report)
    except (OSError, ValueError) as exc:
        print(f"Cannot review YouTube ingest: {exc}", file=sys.stderr)
        return 1
    print(f"Reviewed {report['new_video_count']} new public videos against {len(indexed)} indexed IDs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
