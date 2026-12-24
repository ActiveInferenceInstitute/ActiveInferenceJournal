"""Offline publication reconciliation controls over a temporary Journal."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from review_youtube_ingest import main


VIDEO_ID = "synthetic01"
OTHER_ID = "synthetic02"
ITEM = "data/video/activeinferenceinstitute/Fixture/Fixture_001"
REVIEWED_AT = "2026-01-02T00:15:00+05:30"
CANDIDATE_AT = "2026-01-01T18:45:00Z"


class PublicationReviewTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.index = {"items": [{"path": ITEM, "parts": [OTHER_ID, VIDEO_ID]}]}
        self.metadata = {
            "date": "2024-05-01",
            "parts": [
                {
                    "video_id": OTHER_ID,
                    "url": f"https://www.youtube.com/watch?v={OTHER_ID}",
                    "date": "2024-06-01",
                },
                {
                    "video_id": VIDEO_ID,
                    "url": f"https://www.youtube.com/watch?v={VIDEO_ID}",
                    "date": "2024-07-01",
                    "upload_date": "20240702",
                },
            ],
        }
        self.reviewed = {
            "video_id": VIDEO_ID,
            "title": "Test recording",
            "published_at": REVIEWED_AT,
            "privacy_status": "public",
            "upload_status": "processed",
            "broadcast_status": "none",
            "publication_state": "published",
            "is_scheduled": False,
        }
        self.candidate = {
            "video_id": VIDEO_ID,
            "published_at": CANDIDATE_AT,
            "source_field": "snippet.publishedAt",
        }

    def write_json(self, relative: str, value: object) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value), encoding="utf-8")
        return path

    def audit(self, *candidates: dict) -> tuple[int, str, str]:
        self.write_json("INDEX.json", self.index)
        self.write_json(f"{ITEM}/metadata.json", self.metadata)
        worklist = self.write_json("worklist.json", {
            "channel_id": "UCbPq2w41ZaJSWtpCq4BE6Dg",
            "generated_at": "2026-01-04T12:00:00Z",
            "channel_video_count": 2,
            "new_video_count": 1,
            "new_videos": [self.reviewed],
        })
        candidate_file = self.write_json("candidates.json", candidates)
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = main([
                "--journal", str(self.root), "--worklist", str(worklist),
                "--website-candidates", str(candidate_file),
            ])
        return code, stdout.getvalue(), stderr.getvalue()

    def report(self, *candidates: dict) -> dict:
        code, stdout, stderr = self.audit(*candidates)
        self.assertEqual(code, 0, stderr)
        return json.loads(stdout)

    def test_same_instant_preserves_both_offsets_and_exact_part_provenance(self) -> None:
        report = self.report(self.candidate)
        record = report["records"][0]
        self.assertEqual(record["status"], "matched")
        self.assertEqual(record["reviewed_publication"], {
            "published_at": REVIEWED_AT, "source_field": "new_videos[].published_at",
        })
        self.assertEqual(record["candidate_publication"], {
            "row": 1, "published_at": CANDIDATE_AT, "source_field": "snippet.publishedAt",
        })
        self.assertEqual(record["archive"], [{
            "index_row": 1,
            "path": f"{ITEM}/metadata.json",
            "archive_dates": {
                "date": "2024-05-01",
                "parts[1].date": "2024-07-01",
                "parts[1].upload_date": "20240702",
            },
        }])

    def test_archive_dates_do_not_fill_missing_publication(self) -> None:
        self.reviewed.pop("published_at")
        record = self.report(self.candidate)["records"][0]
        self.assertEqual(record["status"], "unresolved")
        self.assertEqual(record["findings"], ["reviewed_publication_missing"])
        self.assertIsNone(record["reviewed_publication"])
        self.assertEqual(record["archive"][0]["archive_dates"]["parts[1].date"], "2024-07-01")

    def test_publication_requires_explicit_offset_instant_and_source(self) -> None:
        cases = [
            ({"published_at": ""}, "candidate_publication_missing"),
            ({"published_at": "2026-01-01"}, "candidate_publication_invalid"),
            ({"published_at": "2026-01-01T18:45:00"}, "candidate_publication_invalid"),
            ({"published_at": "2026-01-02T00:15:00Z"}, "publication_timestamps_disagree"),
            ({"source_field": " "}, "candidate_provenance_missing"),
            ({"source_field": "parts[].upload_date"}, "candidate_provenance_unsupported"),
        ]
        for changes, finding in cases:
            with self.subTest(changes=changes):
                record = self.report({**self.candidate, **changes})["records"][0]
                self.assertEqual(record["status"], "unresolved")
                self.assertEqual(record["findings"], [finding])

    def test_missing_provenance_cannot_qualify_agreeing_timestamps(self) -> None:
        self.candidate.pop("source_field")
        record = self.report(self.candidate)["records"][0]
        self.assertEqual(record["status"], "unresolved")
        self.assertEqual(record["findings"], ["candidate_provenance_missing"])

    def test_candidate_with_unreviewed_id_cannot_borrow_the_review(self) -> None:
        report = self.report({**self.candidate, "video_id": OTHER_ID})
        self.assertEqual(report["records"][0]["findings"], ["candidate_missing"])
        self.assertEqual(report["unmatched_candidates"], [
            {"row": 1, "finding": "candidate_video_id_not_reviewed"},
        ])

    def test_conflicting_duplicate_candidate_is_not_selected(self) -> None:
        record = self.report(self.candidate, {
            **self.candidate, "published_at": "2026-01-01T18:46:00Z",
        })["records"][0]
        self.assertEqual(record["status"], "unresolved")
        self.assertEqual(record["findings"], ["candidate_video_id_repeated"])
        self.assertEqual(record["candidate_rows"], [1, 2])

    def test_stale_index_part_does_not_qualify_matching_timestamps(self) -> None:
        self.metadata["parts"][1]["video_id"] = "synthetic03"
        record = self.report(self.candidate)["records"][0]
        self.assertEqual(record["status"], "unresolved")
        self.assertEqual(record["archive"], [{
            "index_row": 1,
            "path": f"{ITEM}/metadata.json",
            "finding": "index_metadata_video_ids_disagree",
        }])

    def test_archive_url_for_another_part_cannot_qualify_agreeing_timestamps(self) -> None:
        self.metadata["parts"][1]["url"] = self.metadata["parts"][0]["url"]
        record = self.report(self.candidate)["records"][0]
        self.assertEqual(record["status"], "unresolved")
        self.assertEqual(record["findings"], ["index_record_unverified"])
        self.assertEqual(record["archive"], [{
            "index_row": 1,
            "path": f"{ITEM}/metadata.json",
            "finding": "journal_video_url_mismatch",
        }])

    def test_unindexed_review_cannot_qualify_even_with_an_agreeing_candidate(self) -> None:
        self.index["items"][0]["parts"] = [OTHER_ID]
        record = self.report(self.candidate)["records"][0]
        self.assertEqual(record["status"], "unresolved")
        self.assertEqual(record["findings"], ["video_id_not_in_index"])

    def test_nonpublic_worklist_row_produces_no_report(self) -> None:
        self.reviewed["privacy_status"] = "unlisted"
        code, stdout, stderr = self.audit(self.candidate)
        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn("must be a completed public video", stderr)
        self.assertNotIn(VIDEO_ID, stderr)


if __name__ == "__main__":
    unittest.main()
