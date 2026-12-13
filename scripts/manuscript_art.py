"""Generate or stage the audited manuscript illustrations using the pinned renderer."""

import argparse
import json
import re
import shutil
from collections import Counter
from hashlib import sha256
from pathlib import Path

import yaml
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.patches import Circle, Rectangle

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "docs/manuscript"
ART = ROOT / "publication"
INK, RED, GRAY = "#171717", "#ac1717", "#454545"
MILK, WHITE, PINK = "#ededed", "#ffffff", "#ff8181"


class Plate:
    """Draw in typographic units with the origin at top left."""

    def __init__(self, tag: str, title: str, note: str, dark: bool = False) -> None:
        height = 612 if dark else 802
        self.ink = WHITE if dark else INK
        self.muted = "#cecece" if dark else GRAY
        self.red = PINK if dark else RED
        self.background = INK if dark else WHITE
        self.fig = Figure(figsize=(7, height / 100), dpi=300, facecolor=self.background)
        FigureCanvasAgg(self.fig)
        self.ax = self.fig.add_axes([0, 0, 1, 1], xlim=(0, 700), ylim=(height, 0))
        self.ax.set_axis_off()
        self.text(32, 36, tag, 10.5, self.red, True)
        self.line(32, 60, 668, 60, self.red)
        self.text(32, 100, title, 21, bold=True)
        self.text(32, 142, note, 12, self.muted)

    def text(
        self,
        x: float,
        y: float,
        label: str | int,
        size: float = 12,
        color: str | None = None,
        bold: bool = False,
        anchor: str = "left",
    ) -> None:
        self.ax.text(
            x,
            y,
            str(label),
            color=color or self.ink,
            fontsize=size,
            va="center",
            ha=anchor,
            weight="bold" if bold else "normal",
            family="DejaVu Sans",
        )

    def line(
        self,
        x: float,
        y: float,
        end: float,
        bottom: float,
        color: str | None = None,
        width: float = 1,
    ) -> None:
        self.ax.plot(
            [x, end], [y, bottom], lw=width, color=color or self.muted, zorder=0
        )

    def bar(self, x: float, y: float, width: float, height: float, color: str) -> None:
        self.ax.add_patch(
            Rectangle((x, y - height / 2), width, height, color=color, lw=0)
        )

    def dot(self, x: float, y: float, radius: float, color: str) -> None:
        self.ax.add_patch(Circle((x, y), radius, color=color, lw=0))

    def save(self, path: Path) -> None:
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        for t in self.ax.texts:
            bb = t.get_window_extent(renderer)
            if not (
                self.fig.bbox.contains(bb.x0, bb.y0)
                and self.fig.bbox.contains(bb.x1, bb.y1)
            ):
                raise ValueError(f"Off-page text in {path.name}: {t.get_text()}")
        self.fig.savefig(path, metadata={"Software": "Matplotlib"})


SOURCES = (Path(__file__).resolve(), ROOT / "INDEX.json", PAPER / "claim-ledger.json")


def illustrations() -> dict[str, Plate]:
    # A new live index must never silently replace the cited study population.
    if (
        digest(SOURCES[1])
        != "0daf00394d827157252d4d89295beae298c7051538c16e2c18f0d9157b9aadd1"
    ):
        raise ValueError("Supply INDEX.json from the cited revision 7b1cc00ad1")
    items = json.loads(SOURCES[1].read_bytes())["items"]
    lengths = Counter(len(item["parts"]) for item in items)
    videos = Counter(v for item in items for v in item["parts"])
    observed = (len(items), sum(videos.values()), len(videos))
    claims = {
        c["claim_id"]: c["value"] for c in json.loads(SOURCES[2].read_bytes())["claims"]
    }
    expected = tuple(
        claims[k]
        for k in ("index_item_count", "index_part_count", "index_distinct_video_ids")
    )
    repeated = sorted((v, k) for v, k in videos.items() if k > 1)
    if observed != expected or [k for _, k in repeated] != [2] * 4:
        raise ValueError("Update the analysis for this inventory")
    cover = Plate(
        "CORPUS   /   INDEX  7b1cc00ad1",
        "What counts as a recording?",
        "Each mark represents one indexed item, grouped by part count.",
        True,
    )
    groups = [
        (0, lengths[0]),
        (1, lengths[1]),
        (2, len(items) - lengths[0] - lengths[1]),
    ]
    # Arrange by class so row breaks have no numerical significance.
    for i, k in enumerate(
        sorted((len(o["parts"]) for o in items), key=lambda k: (k == 0, k))
    ):
        x, y = 39 + (i % 38) * 10.25, 193 + (i // 38) * 12
        if k == 1:
            cover.dot(x, y, 3.35, WHITE)
        elif k:
            cover.bar(x - 3.7, y, 7.4, 7.4, PINK)
        else:
            cover.line(x - 3.5, y, x + 3.5, y, "#aaaaaa", 1.7)
    for i, (label, value) in enumerate(
        [
            ("One part", groups[1][1]),
            ("Multiple parts", groups[2][1]),
            ("No listed parts", groups[0][1]),
        ]
    ):
        y = 206 + 80 * i
        cover.text(467, y, value, 21, (WHITE, PINK, "#cccccc")[i], True)
        cover.text(467, y + 30, label, 12, cover.muted)
    cover.line(32, 442, 668, 442, GRAY)
    for x, v, label in zip(
        (32, 257, 482), observed, ("items", "part entries", "distinct IDs")
    ):
        cover.text(x, 489, v, 25, bold=True)
        cover.text(x, 524, label, 12, cover.muted)
    cover.text(
        32,
        573,
        "Four identifiers each appear in two different records.",
        13,
        PINK,
        True,
    )
    parts = Plate(
        "01   /   DISTRIBUTION",
        "How parts accumulate",
        "Each row groups all items with the same number of parts.",
    )
    for x, label in [
        (36, "Parts"),
        (136, "Items"),
        (244, "Entries"),
        (351, "Share of all part entries"),
    ]:
        parts.text(x, 195, label, 11, RED, True)
    for i, (k, count) in enumerate(sorted(lengths.items())):
        y = 239 + 42 * i
        parts.line(32, y - 21, 668, y - 21, MILK)
        for x, val in ((36, k), (136, count), (244, count * k)):
            parts.text(x, y, val, 13, bold=x == 244)
        parts.bar(351, y, 238, 12, MILK)
        parts.bar(351, y, 238 * count * k / observed[1], 12, RED if k > 1 else INK)
        parts.text(665, y, f"{count * k / observed[1]:.1%}", 11, anchor="right")
    parts.line(32, 655, 668, 655, INK)
    parts.text(
        32,
        703,
        f"{groups[2][1]} multipart items contribute {observed[1] - lengths[1]} part entries.",
        15,
        bold=True,
    )
    parts.text(32, 755, "An empty list contributes an item and zero entries.", 12, GRAY)
    ids = Plate(
        "02   /   IDENTIFIER REUSE",
        "Four pairs share an identifier",
        "Each row shows the same ID in two separate item directories.",
    )
    for x, label in [(97, "Item A"), (350, "Video identifier"), (603, "Item B")]:
        ids.text(x, 205, label, 12, RED, True, "center")
    for i, (vid, _) in enumerate(repeated):
        y = 267 + 86 * i
        ids.line(97, y, 222, y)
        ids.line(478, y, 603, y)
        for x in (97, 603):
            ids.dot(x, y, 17, INK)
            ids.text(x, y, str(i + 1), 11, WHITE, True, "center")
        ids.text(350, y, vid, 15, RED, True, "center")
    ids.line(32, 586, 668, 586, MILK, 2)
    ids.text(32, 634, "849 − 4 = 845", 23, bold=True)
    ids.text(
        32, 693, "Count each repeated identifier once in the union.", 13, bold=True
    )
    ids.text(
        32, 746, "Use metadata to decide how to treat secondary records.", 12, GRAY
    )
    return {"cover": cover, "parts": parts, "reuse": ids}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def prepare(draw: bool = False) -> None:
    """Bind each staged file to its source, alternative text and stored digest."""
    config = yaml.safe_load((PAPER / "config.yaml").read_text())["paper"]
    figures = ART / "figures"
    records = {}
    if config["cover"]["image"] != "figures/cover.png":
        raise ValueError("Expected the cover image first")
    pages = illustrations()
    if config["frontmatter"] != [f"front_{name}.md" for name in list(pages)[1:]]:
        raise ValueError("Graphic order differs from the manuscript")
    for name, graphic in pages.items():
        path = figures / f"{name}.png"
        if draw:
            figures.mkdir(exist_ok=True)
            graphic.save(path)
        if name == "cover":
            alt = config["cover"]["alt"]
        else:
            md = ART / f"front_{name}.md"
            (alt,) = re.findall(
                r"!\[([^\]]+)\]\(\./figures/" + name + r"\.png\)\{#fig:" + name + r"\}",
                md.read_text(),
            )
        if not alt.strip():
            raise ValueError(f"Missing alternative text for {name}")
        records[name] = {
            "label": f"fig:{name}",
            "filename": path.name,
            "png_sha256": digest(path),
            "alt_text": alt,
            "generated_by": "scripts/manuscript_art.py",
            "source_sha256": {str(p.relative_to(ROOT)): digest(p) for p in SOURCES},
        }
    registry = {
        "schema_version": "manuscript_figures_v1",
        "figures": list(records.values()),
    }
    manifest = figures / "figure_registry.json"
    if draw:
        manifest.write_text(
            json.dumps(registry, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
        )
        return
    if json.loads(manifest.read_text()) != registry:
        raise ValueError(
            "Illustration sources, captions or images changed. Review and redraw."
        )
    for filename in config["frontmatter"]:
        # Keep the illustrated front matter together outside the corpus docs.
        page = PAPER / filename
        source = ART / filename
        if page.exists() and page.read_bytes() != source.read_bytes():
            raise FileExistsError(f"Refusing to overwrite a different file: {page}")
        shutil.copyfile(source, page)
    output = ROOT / "output/figures"
    output.mkdir(parents=True, exist_ok=True)
    for path in [manifest, *(figures / f"{name}.png" for name in records)]:
        shutil.copyfile(path, output / path.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--draw", action="store_true", help="Rebuild the original artwork and registry"
    )
    prepare(parser.parse_args().draw)
