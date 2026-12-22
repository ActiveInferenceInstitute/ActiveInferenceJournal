# ActiveInferenceJournal

Content of the Active Inference Journal — transcripts, metadata, captions, translations,
and curated materials from the [Active Inference Institute](https://www.youtube.com/@ActiveInference)
video library.

<a href="https://doi.org/10.5281/zenodo.21074926"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.21074926.svg" alt="DOI"></a>
[![Journal integrity](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/actions/workflows/journal-integrity.yml/badge.svg)](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/actions/workflows/journal-integrity.yml)

Learn more: https://activeinference.institute/learning/ ·
Site: https://activeinferenceinstitute.github.io/ActiveInferenceJournal/ ·
Tooling: https://github.com/ActiveInferenceInstitute/Journal_Utilities

## Contents

- [Status](#status)
- [Layout](#layout)
- [Branches and audio](#branches-and-audio)
- [Using this repository](#using-this-repository)
- [Documentation](#documentation)
- [Provenance](#provenance)
- [InstituteOS sidecar](#instituteos-sidecar)

## Status

The coverage target is that every non-duplicate video in the supplied channel
manifest belongs to exactly one canonical item. Validation uses the pinned
Journal-Utilities manifest; it does not enumerate the live channel or establish
current hosted CI status. Hosted GitHub Actions is currently unavailable for
the organization (billing lock, first recorded 2026-11-12; see [`TO-DO.md`](TO-DO.md)),
so the local release gate `./run.sh all` is the evidence for a merge. The repository is **generated**: the per-item `metadata.json` core
keys, `transcript.*`, `captions/`, `translations/`, `INDEX.json`/`INDEX.md` and the
item/series `README.md` files are produced by
[Journal-Utilities](https://github.com/ActiveInferenceInstitute/Journal_Utilities) and
hand edits to them are overwritten on the next run. There is **no build step**: the
gate is [`./run.sh`](run.sh) (the arms CI runs), and the static-site build and the
channel ingest run from a Journal-Utilities checkout (see
[Operations](docs/OPERATIONS.md)).

- **Works offline:** cloning, browsing, grepping and editing the hand-editable files
  (see [`CONTRIBUTING.md`](CONTRIBUTING.md)).
- **Uses pinned Journal-Utilities:** index/transcript validation executes a fresh
  exact-commit snapshot. A sibling working tree is not required as executable
  source; the static-site workflow uses its separately pinned producer checkout.
- **Needs network:** the weekly ingest workflow (YouTube enumeration via `yt-dlp`).
- **Not on `main`:** audio — the 64 kbps media are files on the [`audio-64k`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/audio-64k) release; `scripts/fetch_audio.sh` puts them in place. Also curated frame captures (`assets/images/*.png`) and raw ASR dumps (`assets/notes/*.json`) of 100 KB or more that no note links to: [`curated-assets-v1`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/curated-assets-v1) release; `scripts/fetch_release_assets.sh` puts them in place. The generator-owned raw layers — `transcript.json`, `captions/**/*.srt`, `translations/**/*.srt`, and legacy `assets/csv/*.csv` — are on the [`raw-transcripts-v1`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/raw-transcripts-v1) and [`2026-12-09`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/2026-12-09) releases; `scripts/fetch_release_assets.sh raw` restores them (see [Raw layers](#raw-layers)).

## Layout

Content is **source-namespaced** so other channels and non-video sources can live
alongside, e.g. `data/video/<other-channel>/…` or `data/<other-type>/<source>/…`:

```
data/video/activeinferenceinstitute/<Series>/<item>/
  metadata.json     # canonical: series, item, parts[{video_id, url, title, duration, upload_date, speakers}]
  transcript.txt    # derived speaker-labeled text (part-tagged when multi-part)
  transcript.json   # raw diarized segments — release-hosted (see Raw layers)
  captions/         # original-language .srt — release-hosted (+ youtube_captions.txt stays tracked)
  translations/     # translated .srt — release-hosted (per language)
  assets/           # images (release-hosted when unlinked), html, prose, appendices, bibliography, csv (release-hosted)
  README.md         # human nav: titles, links, contents
docs/               # technical documentation (SCHEMA.md, …)
INDEX.json          # machine entry point: every item, its videos, paths
INDEX.md            # human index, grouped by series
```

Current item and video totals are generated in [`INDEX.json`](INDEX.json).
Deliberate duplicate records are marked with `duplicate_of`; the index reports
both indexed video records and unique video IDs. Coverage is assessed against the
supplied manifest, not guaranteed against the live channel. Indexed videos without
a more specific series live under `Other/`.

## Branches and audio

- **`main`** is the only branch: everything above, **without audio** (lightweight to clone).
- **Audio** (77 files, about 806 MB, re-encoded to 64 kbps) is attached to the [`audio-64k`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/audio-64k) release.
  `scripts/fetch_audio.sh` downloads it into `<item>/audio/<name>.64k.m4a` (gitignored) and checks
  each file against `data/audio-manifest.tsv` (asset, bytes, SHA-256, path).
  Pass a pattern to fetch part of it, e.g. `scripts/fetch_audio.sh BookStream_001`.
- **Curated frame captures and raw ASR dumps** (935 files, about 871 MB: `<item>/assets/images/*.png`
  and `<item>/assets/notes/*.json` of 100 KB or more that no note links to) are attached to the
  [`curated-assets-v1`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/curated-assets-v1) release. `scripts/fetch_release_assets.sh` puts them back in place
  and checks each against `data/release-manifest.tsv` (same columns; same pattern argument).

### Raw layers

The immutable raw diarization and caption layers are generator-owned, so the tarballs are release
assets and only their manifests are tracked. Nothing here rewrites history.

| Layer | Files | Size | Release tag | Tracked manifest |
| --- | ---: | ---: | --- | --- |
| `transcript.json` over 1 MiB | 230 | 645 MB | [`raw-transcripts-v1`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/raw-transcripts-v1) | [`data/raw-layers-raw-transcripts-v1.tsv`](data/raw-layers-raw-transcripts-v1.tsv) |
| `transcript.json` up to 1 MiB | 214 | 150 MB | [`2026-12-09`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/2026-12-09) | [`data/raw-layers-2026-12-09.tsv`](data/raw-layers-2026-12-09.tsv) |
| `captions/**/*.srt` | 923 | 112 MB | [`2026-12-09`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/2026-12-09) | [`data/raw-layers-2026-12-09.tsv`](data/raw-layers-2026-12-09.tsv) |
| `translations/**/*.srt` | 3,136 | 527 MB | [`2026-12-09`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/2026-12-09) | [`data/raw-layers-2026-12-09.tsv`](data/raw-layers-2026-12-09.tsv) |
| `assets/csv/*.csv` | 1,712 | 224 MB | [`2026-12-09`](https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/2026-12-09) | [`data/raw-layers-2026-12-09.tsv`](data/raw-layers-2026-12-09.tsv) |

`data/release-manifest-<tag>.tsv` holds each tarball's asset name, byte size and SHA-256;
`data/raw-layers-<tag>.tsv` holds the `layer  asset  bytes  sha256  path` row for every member file.
Three `captions/` SRTs whose generated names contain a newline cannot be encoded in that TSV
contract; they stay tracked, as do the 25 legacy uppercase `Translations/` SRTs. Everything else
in those directories that is hand-maintained or derived (`transcript.txt`, `captions/youtube_captions.txt`, `metadata.json`, `README.md`, notes and
`.simple.*` intermediates) is not part of a raw-layer manifest.

```bash
scripts/fetch_release_assets.sh raw                    # all raw layers, about 1.66 GB
scripts/fetch_release_assets.sh raw 'LiveStream_055'   # only paths matching this grep -E pattern
python3 scripts/gate/raw_layers.py --journal .         # verify installed files without downloading
```

The fetch checks the tarball digest before extracting and each member digest before replacing a
file, skips files that already match, and removes partial downloads. `./run.sh full` runs the same
inventory check first: missing or mismatched files fail with `raw layers: FAIL` and
`restore them with: scripts/fetch_release_assets.sh raw`; a bad download or member stops with
`checksum mismatch: <asset|path>` and leaves the existing file untouched.

## Using this repository

Clone it (add `--depth 1` for a lightweight copy: a shallow clone fetches only the tip tree, which
no longer contains the release bytes; history is not rewritten, so a full clone still carries them):

```bash
git clone https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal.git
cd ActiveInferenceJournal && scripts/fetch_audio.sh  # optional: add the audio (about 806 MB)
scripts/fetch_release_assets.sh                      # optional: curated frame captures and ASR dumps (about 871 MB)
scripts/fetch_release_assets.sh raw                  # optional: raw transcript/caption/CSV layers (about 1.66 GB)
```

Browse or consume the content offline: start from [`INDEX.json`](INDEX.json) (machine)
or [`INDEX.md`](INDEX.md) (human), then read each item's `metadata.json` and
`transcript.txt`. The static reader site is published at
https://activeinferenceinstitute.github.io/ActiveInferenceJournal/.

Browsing requires nothing to install or build. Validation runs from this checkout;
cold Journal-Utilities acquisition and GNN provisioning can require network and
an appropriate runtime. Run Journal-Utilities directly when changing the generator
(enrichment is dry-run unless `--apply` is passed):

```bash
./run.sh all                     # lint, docs, identity, full, gnn; stop at first failure
```

```bash
cd ../Journal_Utilities
uv run python scripts/enrich_metadata.py --journal ../ActiveInferenceJournal --apply
uv run python scripts/generate_journal_indexes.py --journal ../ActiveInferenceJournal
uv run python run.py journal-check   # read-only integrity gate
```

See [Operations](docs/OPERATIONS.md) for every arm, workflow and pin.

## Documentation

- Technical docs index (schema, organization, pipeline, operations): [`docs/`](docs/README.md).
- Flat index of every long-lived doc: [`docs/documentation-index.md`](docs/documentation-index.md).
- Gate arms and measured timings: [`docs/OPERATIONS.md`](docs/OPERATIONS.md) and [`docs/_generated/gate-timings.md`](docs/_generated/gate-timings.md).
- Contribution guide (what to edit vs. generated): [`CONTRIBUTING.md`](CONTRIBUTING.md).
- Security rules (credentials, audio): [`SECURITY.md`](SECURITY.md).
- Scoped improvement list and open items: [`TO-DO.md`](TO-DO.md).
- Citation (Zenodo DOI): [`CITATION.cff`](CITATION.cff).
- Agent conventions: [`AGENTS.md`](AGENTS.md).

## Provenance

Transcripts and metadata are produced from Institute YouTube content by
[Journal-Utilities](https://github.com/ActiveInferenceInstitute/Journal_Utilities).
Most transcripts are WhisperX-diarized: `transcript.json` holds the immutable raw
segments (`SPEAKER_NN`), human speaker identifications are recorded in
`metadata.json` `parts[].speakers`, and `transcript.txt` is regenerated from the
two (`Journal-Utilities/scripts/apply_speaker_names.py`). Items without diarization yet carry
YouTube-caption text; original captions always remain under `captions/`.
Private/unlisted videos are not transcribed. See [`docs/SCHEMA.md`](docs/SCHEMA.md)
("Transcripts — raw vs derived").

## License

Transcripts, metadata, captions, and translations in this repository are licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](LICENSE), the Active Inference Institute's standard license for open materials. Please credit the Active Inference Institute when reusing them.

## InstituteOS sidecar

This repository carries a committed [`.aii/`](.aii/README.md) sidecar with curated
InstituteOS metadata (`aii-sidecar/v1`): category, maturity, ecosystem relations,
key artifacts, provenance, and portable tasks. Internal InstituteOS tooling
reads it. The sidecar does not affect the project's build or runtime.

## Active Inference Skills

See the [repository skill bundle](skills/README.md) for portable procedures, their source revisions, and installation instructions.
