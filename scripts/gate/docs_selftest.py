"""Offline Markdown regressions using real documents and the owning checker.

run() is called by the docs arm. Temporary roots replace only checker configuration;
link resolution, heading extraction and docs-index coverage use production code.
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import arm_bench
import arm_docs


class DocsTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.docs = self.root / "docs"
        self.docs.mkdir()
        self.index = self.docs / "documentation-index.md"
        configured = {
            "ROOT": self.root,
            "DOCS": self.docs,
            "INDEX": self.index,
            "failures": [],
            "_anchors": {},
        }
        original = {name: getattr(arm_docs, name) for name in configured}
        self.addCleanup(self.restore_configuration, original)
        for name, value in configured.items():
            setattr(arm_docs, name, value)

    @staticmethod
    def restore_configuration(original: dict) -> None:
        for name, value in original.items():
            setattr(arm_docs, name, value)

    def document(self, relative: str, text: str) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_generation_is_deterministic_and_docs_rejects_drift(self) -> None:
        document = self.docs / "timings.md"
        receipt = self.docs / "measurements.json"
        receipt.write_bytes(arm_bench.RECEIPT.read_bytes())
        with patch.multiple(arm_bench, DOC=document, RECEIPT=receipt):
            expected = arm_bench.rendered_timings()
            self.assertEqual(expected, arm_bench.rendered_timings())
            document.write_bytes(expected.encode())
            self.assertIsNone(arm_bench.timing_problem())
            for stale in (expected + "stale prose", expected.replace("s |", "0s |", 1)):
                document.write_bytes(stale.encode())
                arm_docs.check_timings()
                self.assertEqual(len(arm_docs.failures), 1)
                self.assertIn("differs from its producer", arm_docs.failures.pop())
            document.write_bytes(expected.encode())
            data = json.loads(receipt.read_bytes())
            data["arms"]["docs"] += 1
            receipt.write_text(json.dumps(data), encoding="utf-8")
            self.assertIsNotNone(arm_bench.timing_problem())
            receipt.write_text("{}", encoding="utf-8")
            self.assertIn("cannot verify", arm_bench.timing_problem())

    def test_bench_render_and_check_do_not_remeasure(self) -> None:
        document = self.docs / "timings.md"
        receipt = self.docs / "measurements.json"
        original = arm_bench.RECEIPT.read_bytes()
        receipt.write_bytes(original)
        with (
            patch.multiple(arm_bench, DOC=document, RECEIPT=receipt),
            patch.object(arm_bench, "measure", side_effect=SystemExit("fixture failure")) as measure,
        ):
            self.assertEqual(arm_bench.run(["--render"]), 0)
            self.assertEqual(arm_bench.run(["--check"]), 0)
            measure.assert_not_called()
            with self.assertRaisesRegex(SystemExit, "fixture failure"):
                arm_bench.run(["--write"])
            self.assertEqual(receipt.read_bytes(), original)
            self.assertIsNone(arm_bench.timing_problem())

    def test_new_arm_does_not_require_an_invented_measurement(self) -> None:
        with (
            patch.object(arm_bench, "MEASURED", [*arm_bench.MEASURED, "example"]),
            patch.dict(arm_bench.ARMS, {"example": "fixture"}),
        ):
            self.assertIn("| new arm | unmeasured | `example` |", arm_bench.rendered_timings())

    def test_current_lead_pin_is_checked_separately_from_history(self) -> None:
        gnn = arm_docs.read_pin(arm_docs.GNN_PIN)
        current = f"`{gnn['tag']}` (`{gnn['revision'][:8]}`)"
        todo = self.document("TO-DO.md", f"Earlier commit `deadbeef`\nThe current lead pin is {current}.\n")
        with patch.object(arm_docs, "PIN_DOCS", []):
            arm_docs.check_documented_pins()
            self.assertEqual(arm_docs.failures, [])
            todo.write_text("The current lead pin is `v0.0.0` (`deadbeef`).\n", encoding="utf-8")
            arm_docs.check_documented_pins()
            self.assertEqual(len(arm_docs.failures), 1)
            self.assertIn(current, arm_docs.failures[0])

    def test_garden_heading_and_repeated_inline_words_resolve(self) -> None:
        architecture = self.document(
            "docs/ARCHITECTURE.md",
            "# Architecture\n\n"
            "### `discord_bot.py` — the Iris Discord bot\n"
            "### `discord_bot.py` — the Iris Discord bot\n"
            "### discord_bot.py — the Iris Discord bot\n"
            "[First](#discord_botpy--the-iris-discord-bot)\n"
            "[Second](#discord_botpy--the-iris-discord-bot-1)\n"
            "[Third](#discord_botpy--the-iris-discord-bot-2)\n",
        )
        readme = self.document(
            "README.md",
            "[Discord](docs/ARCHITECTURE.md#discord_botpy--the-iris-discord-bot)\n"
            "[Repeated](docs/ARCHITECTURE.md#discord_botpy--the-iris-discord-bot-2)\n",
        )
        arm_docs.check_links([readme, architecture])
        self.assertEqual(arm_docs.failures, [])
        self.assertEqual(
            arm_docs.anchors(architecture),
            {
                "architecture",
                "discord_botpy--the-iris-discord-bot",
                "discord_botpy--the-iris-discord-bot-1",
                "discord_botpy--the-iris-discord-bot-2",
            },
        )

    def test_different_code_headings_do_not_share_duplicate_numbers(self) -> None:
        path = self.document(
            "README.md",
            "## `alpha.py`\n## `beta.py`\n## alpha.py\n"
            "[Alpha](#alphapy)\n[Beta](#betapy)\n[Again](#alphapy-1)\n",
        )
        arm_docs.check_links([path])
        self.assertEqual(arm_docs.failures, [])
        self.assertEqual(arm_docs.anchors(path), {"alphapy", "betapy", "alphapy-1"})

    def test_links_inside_inline_code_are_not_checked(self) -> None:
        path = self.document(
            "README.md",
            "# Real\n"
            "`[missing](absent.md)`\n"
            "`![missing image](absent.png)`\n"
            "`[reference]: absent.md`\n"
            "[Real](#real)\n",
        )
        arm_docs.check_links([path])
        self.assertEqual(arm_docs.failures, [])

    def test_code_links_do_not_make_a_doc_reachable(self) -> None:
        self.document("docs/hidden.md", "# Hidden\n")
        self.index.write_text(
            "# Index\n`[Hidden](hidden.md)`\n`[hidden]: hidden.md`\n",
            encoding="utf-8",
        )
        arm_docs.check_docs_index()
        self.assertEqual(
            arm_docs.failures,
            ["docs/hidden.md is not reachable from docs/documentation-index.md"],
        )
        arm_docs.failures.clear()
        self.index.write_text("# Index\n[Hidden](hidden.md)\n", encoding="utf-8")
        arm_docs.check_docs_index()
        self.assertEqual(arm_docs.failures, [])

    def test_fences_and_comments_do_not_claim_headings_or_links(self) -> None:
        path = self.document(
            "README.md",
            "# Visible\n"
            "<!--\n## `same`\n[Missing](comment.md)\n-->\n"
            "```md\n## `same`\n[Missing](fenced.md)\n```\n"
            "~~~md\n## `same`\n[Missing](tilde.md)\n~~~\n"
            "## `same`\n[Visible](#same)\n",
        )
        arm_docs.check_links([path])
        self.assertEqual(arm_docs.failures, [])
        self.assertEqual(arm_docs.anchors(path), {"visible", "same"})

    def test_missing_anchor_and_real_link_still_fail_at_original_lines(self) -> None:
        path = self.document(
            "README.md",
            "# `alpha.py`\n"
            "<!-- hidden\ncomment -->\n"
            "```md\n[Ignored](nope.md)\n```\n"
            "`[Ignored](also-nope.md)`\n"
            "[Wrong](#betapy)\n"
            "[Missing](real-missing.md)\n",
        )
        arm_docs.check_links([path])
        self.assertEqual(
            arm_docs.failures,
            [
                "README.md:8: missing anchor `#betapy` in this file",
                "README.md:9: link `real-missing.md` does not resolve",
            ],
        )

    def test_docs_index_ignores_fenced_and_commented_links(self) -> None:
        self.document("docs/hidden.md", "# Hidden\n")
        self.index.write_text(
            "# Index\n<!-- [Hidden](hidden.md) -->\n"
            "```md\n[Hidden](hidden.md)\n```\n",
            encoding="utf-8",
        )
        arm_docs.check_docs_index()
        self.assertEqual(
            arm_docs.failures,
            ["docs/hidden.md is not reachable from docs/documentation-index.md"],
        )


    def test_literal_code_links_retain_words_without_becoming_links(self) -> None:
        path = self.document(
            "README.md",
            "## `[label](missing.md)`\n"
            "## ``[label](other.md)``\n"
            "## [Visible `label`](README.md)\n"
            "[First](#labelmissingmd)\n"
            "[Second](#labelothermd)\n"
            "[Third](#visible-label)\n"
            "``[Ignored](absent.md) with a `literal` tick``\n",
        )
        arm_docs.check_links([path])
        self.assertEqual(arm_docs.failures, [])
        self.assertEqual(
            arm_docs.anchors(path),
            {"labelmissingmd", "labelothermd", "visible-label"},
        )


def run() -> list[str]:
    result = unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromTestCase(DocsTests).run(result)
    return [f"selftest: {test.id()}\n{detail}" for test, detail in result.errors + result.failures]


if __name__ == "__main__":
    import sys

    problems = run()
    for problem in problems:
        print(problem, file=sys.stderr)
    sys.exit(1 if problems else 0)
