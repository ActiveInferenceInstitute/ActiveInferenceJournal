# Operations - gate, CI and deployment

This repository holds content. Its gate and its deployment are the same code
whether they run on a laptop or on GitHub Actions: everything starts at
[`./run.sh`](../run.sh), and each workflow step calls one arm of it. No command
is duplicated in YAML.

## Gate arms

```bash
./run.sh            # list the arms
./run.sh lint       # workflow action pins, pin-file schemas, shipped JSON, offline regressions
./run.sh docs       # relative links, anchors, docs index coverage, documented pins
./run.sh identity   # publishing contract: record ids plus the schema digest
./run.sh fast       # pinned Journal-Utilities derived-index check
./run.sh full       # split transcripts, integrity gate, manifest reconciliation
./run.sh gnn        # pinned Generalized Notation Notation conformance
./run.sh all        # lint, docs, identity, full, gnn (fast is a subset of full)
./run.sh bench --check  # verify the complete timing document offline
./run.sh bench --render # refresh its presentation using recorded measurements
./run.sh bench --cold   # measure every arm and rebuild the GNN environment
```

| Arm | Cost | What it proves |
| --- | --- | --- |
| `lint` | seconds | Every `uses:` is pinned to a 40-hex commit, every workflow declares `name`/`on`/`permissions`, the Journal-Utilities checkout takes its ref from the pin file rather than a literal SHA, both pin files match their schema, and shipped JSON parses. Runs the offline regression suites below. |
| `docs` | seconds | Relative Markdown links, exact-case paths, anchors, docs-index reachability, byte-for-byte timing reproduction and documented pins; isolated real-file regressions preserve inline-code heading words and duplicate suffixes while ignoring code links, comments and fences. |
| `identity` | unmeasured for this source cohort | Contained corpus paths; schema-declared INDEX/metadata series, item, ordered parts and duplicate projection; Boolean transcript presence; session-to-part membership; local artifact digests and real-file selftests. This is not a general JSON Schema validator or live-channel check. |
| `fast` | ~1 s | `generate_journal_indexes.py --journal . --check` against the pinned Journal-Utilities: `INDEX.json`/`INDEX.md` are not stale. |
| `full` | ~30 s | The split-transcript check, the read-only `validate_journal.py` gate, and the manifest staleness/reconciliation report (E13). |
| `gnn` | minutes, network | The pinned GNN parser installs at the pinned revision, reports the pinned version, and parses/type-checks every `*.gnn.md` sketch (or the pinned upstream exemplar when the repository has none). The arm accepts only a literal `True` from the type checker's three-valued sentinel (`True`/`2`/`False`) and runs its own verdict selftest so a truthiness test cannot regress. |

The offline `lint`, `docs` and `identity` arms require no Python package
installation. `lint` uses local Git, Bash and either `sha256sum` or `shasum`.
It runs the following suites, which can also be run individually.

```bash
python3 -B scripts/gate/common_selftest.py  # snapshot fixtures in temporary Git repositories
python3 -B scripts/gate/cli_selftest.py     # dispatcher order, option routing and failures
python3 -B scripts/gate/audio_selftest.py   # offline audio restore and checksum failures
python3 -B scripts/gate/schema_selftest.py  # real nullable record, optional draft 2020-12
```

The last suite always checks required fields and type declarations. It also
uses `jsonschema` when already installed. The snapshot and dispatcher fixtures
do not fetch a producer or run a live ingest.

There is no `types` arm because the repository ships no typed source. `fast` and
`full` also need the pinned Journal-Utilities objects and their admitted runtime.
`gnn` builds an isolated environment because its pinned package declares
`requires-python >=3.12,<3.15`; provisioning requires separate authority and an
appropriate interpreter.

That environment is keyed by repository, **revision** and interpreter, and the
installed parser is bound to the pin by the commit id pip records in
`direct_url.json`. A version string is not enough: bumping the revision while
the tag stays the same leaves `gnn.__version__` unchanged, so a version-keyed
cache would verify the old parser and print the new pin. Changing the pin
rebuilds the environment, and `verify` refuses a parser built from any other
commit.

Pinned revisions live in two files and nowhere else:

| Pin | File | Schema |
| --- | --- | --- |
| Journal-Utilities | [`.github/journal-utilities-pin.json`](../.github/journal-utilities-pin.json) | `journal-utilities-pin/v1` |
| GNN | [`.github/gnn-pin.json`](../.github/gnn-pin.json) | `gnn-importer-pin/v1` |

The Journal-Utilities pin carries two roles. The integrity gate, Pages
builder and `./run.sh` use `gate`, the top-level `revision`. The weekly ingest
workflow uses `ingest` for its enumeration and scaffold preview. Workflows
read each revision through `python3 scripts/gate/pin.py --revision [--role ingest]`.

[Gate timings](_generated/gate-timings.md) renders the original baseline and
the [recorded after measurements](_generated/gate-measurements.json). The
`docs` arm and `./run.sh bench --check` compare the entire document with a fresh
render. Use `./run.sh bench --render` after changing the presentation. Only an
authorized `./run.sh bench` or `./run.sh bench --cold` measures all arms and
updates the receipt. A historical duration does not predict a new run.

## Workflows

| Workflow | File | Trigger | Purpose |
| --- | --- | --- | --- |
| Validate journal integrity | [`journal-integrity.yml`](../.github/workflows/journal-integrity.yml) | `pull_request` touching `data/**`, `INDEX.json`, `scripts/**`, `.github/journal-utilities-pin.json`, or `.github/workflows/deploy-pages.yml` (advisory, non-required); `workflow_call` from `deploy-pages.yml` on matching `main` pushes | `lint`, `docs` and `identity` run offline. After restoring the raw layers, `full` runs against the pinned Journal-Utilities and includes `fast`. There is no `push` trigger, so `main` pushes run the gate once through the deploy workflow. |
| GNN conformance | [`gnn-conformance.yml`](../.github/workflows/gnn-conformance.yml) | `pull_request` and `push` to `main` touching `**.gnn.md`, `.github/gnn-pin.json`, or `.github/workflows/gnn-conformance.yml` | The `gnn-conformance` job, display name `gnn conformance (pinned)`: `./run.sh gnn`. |
| Deploy GitHub Pages | [`deploy-pages.yml`](../.github/workflows/deploy-pages.yml) | `push` to `main` touching `data/**`, `INDEX.json`, `scripts/**`, `.github/journal-utilities-pin.json`, or `.github/workflows/deploy-pages.yml`; `workflow_dispatch` | Runs the integrity gate, then builds and deploys the static site bundle. |
| Weekly ingest | [`weekly-ingest.yml`](../.github/workflows/weekly-ingest.yml) | `workflow_dispatch` only (draft) | Secret-free channel enumeration, new-video delta, scaffold preview, reconciliation report. |

### Why GNN conformance is a separate workflow

The GNN arm installs a package from git, which took ~179 s cold on this host -
an order of magnitude more than everything else combined. While it lived in the
same workflow file, `deploy-pages.yml` inherited it through
`uses: ./.github/workflows/journal-integrity.yml`, so every Pages deploy waited
for a pip install it never uses. The job key (`gnn-conformance`) and display
name (`gnn conformance (pinned)`) are unchanged; only its workflow file moved.

### Validate journal integrity

The `validate` job checks out the journal and the pinned Journal-Utilities
revision. It runs lint, docs, and identity, restores the release-hosted raw layers,
and runs full, which includes the fast checks. The steps formerly inline
heredocs in the workflow are now `scripts/gate/arm_manifest.py` and the
`fast`/`full` arms, so the locally reproduced command and the CI command are
literally the same file.

The reconciliation script reports manifest age, duplicate IDs and differences
between manifest and INDEX part IDs. In the current `full` invocation, whole-day
`age_days > 7` and duplicate IDs warn without failing this reporting step.
The existing `arm_manifest.py --strict` makes either warning return 1; `full`
does not pass it. Set differences remain printed diagnostics even in strict
mode; producer integrity validation is a separate check. Strict-policy adoption
and scheduled refresh remain maintainer decisions.

### Refresh the video list

The list is `data/output/channel_videos.json` in Journal-Utilities. The gate reads
it at the pinned `gate` revision. No schedule refreshes it, so a maintainer does.

1. In a Journal-Utilities checkout, run the enumeration in its
   [ingest guide](https://github.com/ActiveInferenceInstitute/Journal_Utilities/blob/main/docs/pipeline/m3-ingest.md).
   It needs no API key. Set each `view_count` to `null`, compare the result with the
   previous list, and submit it there.
2. Ingest the new videos into this repository. Run this step on a home or office
   connection: YouTube refuses video details to cloud machines.
3. Move the `gate` revision in the pin file to the merged list, then run
   `./run.sh full`. The integrity check fails while a listed video is missing here.

### Deploy GitHub Pages

The build job checks out Journal-Utilities at the pin, then runs
`python3 utilities/scripts/build_pages_site.py --journal journal --output _site --apply`.
`--apply` is required - the builder is dry-run by default and would publish an
empty site without it. A `.nojekyll` file is written so the emitted bundle is
served verbatim: this is a static HTML bundle, **not** a Jekyll build. After
deploying, a smoke test asserts HTTP 200 for `index.html`, `manifest.json`,
`.nojekyll`, `sitemap.xml`, `robots.txt`, one path-keyed item page and its
payload, and that the item page's `rel="canonical"` link is server-rendered.

The static per-item pages are specified in [`m4-site-spec.md`](site/m4-site-spec.md).

### Weekly ingest (draft)

`weekly-ingest.yml` is **dispatch-only** while it is a draft: a guard step fails
the run unless it was triggered by `workflow_dispatch`. It is secret-free by
design - channel enumeration and new-video resolution run on `yt-dlp`, so no API
key is configured. It enumerates the channel, prints dry-run scaffold previews,
and uploads an ingest worklist, a channel manifest and a reconciliation report as
artifacts. Add a `schedule:` only after reviewing the
[Journal-Utilities ingest guide](https://github.com/ActiveInferenceInstitute/Journal_Utilities/blob/main/docs/pipeline/m3-ingest.md)
and removing the guard.

For the self-hosted Data API inventory and public backlog review, use the
[YouTube handoff](youtube/HANDOFF.md#review-the-public-ingest-backlog).

## Dependency updates

[`.github/dependabot.yml`](../.github/dependabot.yml) opens grouped, weekly pull
requests for GitHub Actions updates. Journal-Utilities and the GNN parser are
pinned by commit SHA (tag and branch refs drift silently), so those bumps are
reviewed changes to the pin files rather than automatic updates.

## Local validation

`./run.sh all` is the release gate, and it is what a pull request should be
screened with. Two notes about running it here:

- `fast` and `full` execute fresh context-managed snapshots of pinned Git objects.
  Warm objects can be reused, but executable snapshots are never reused, including
  in CI. `--utilities PATH` or `$GATE_JU_CLONE` is an explicit object source:
  it must already contain the exact commit, regardless of HEAD; invalid explicit
  sources fail without fetching. Without an explicit source, local/cache objects
  are preferred and cold acquisition uses a new owned bare store. A `.gate-pin`
  stamp alone is insufficient. Caller working-tree bytes are preserved.
- `gnn` needs network on a cold cache and a Python in the pinned package's range.
- `all` validates every option before effects, then runs lint, docs, identity,
  full and gnn, stopping at the first nonzero result. Its `--utilities PATH`
  goes only to full and `--cold` only to gnn. Direct fast/full `--utilities`,
  direct gnn `--cold` and bench `--cold` remain available.
- `full` first verifies the raw-layer manifests. It then fetches the split-session
  sources named by the pinned Journal-Utilities corpus release (`corpus-full-json-2026-12`)
  that the repair check reads — 32 members, one bundle. The bundle is cached under
  `$GATE_CACHE` (default `$TMPDIR/aij-gate`), so a cold run downloads about 152 MB once.
  Fetch the Journal's own raw layers before `full`; `fast` does not need either.

`lint`, `docs` and `identity` are offline subsets, not release, scientific,
hosted-CI or live-channel acceptance.

## Branch model

- `main` (the only branch) - content without audio.
- Audio: `<item>/audio/<name>.64k.m4a` (64 kbps) are assets of the `audio-64k` GitHub release,
  listed with checksums in `data/audio-manifest.tsv`; `scripts/fetch_audio.sh` restores them.
  It compares the file digest from `sha256sum` or `shasum -a 256` before replacement.

Audio is never committed to `main` (`.gitignore` excludes `audio/` and `*.m4a`). To add or replace
audio, upload the file to the `audio-64k` release and add its row to `data/audio-manifest.tsv`.

Curated frame captures (`assets/images/*.png`) and raw ASR dumps (`assets/notes/*.json`) of 100 KB or
more that no note links to are assets of the `curated-assets-v1` release, listed in
`data/release-manifest.tsv`; `scripts/fetch_release_assets.sh` restores them. `.gitignore` excludes
new files of those kinds; an image a note links to is added with `git add -f`, anything else goes to
a release with its manifest row.

The generator-owned raw layers (`transcript.json`, `captions/**/*.srt`, `translations/**/*.srt`,
legacy `assets/csv/*.csv`) are assets of the `raw-transcripts-v1` and `2026-12-09` releases, listed in
`data/raw-layers-<tag>.tsv` plus `data/release-manifest-<tag>.tsv`.
`scripts/fetch_release_assets.sh raw` restores and checks them; `./run.sh full` verifies the same
inventory before the pinned generators read it. `.gitignore` excludes the release-listed kinds, and
the repository never commits them. Three newline-named `captions/` SRTs cannot be written as TSV
paths and stay tracked. See [`SCHEMA.md#where-raw-layers-live`](SCHEMA.md#where-raw-layers-live) for
the layer table, counts and failure messages.
