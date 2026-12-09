# Agent guide — ActiveInferenceJournal

A source-namespaced **data repository**: transcripts, metadata, captions, translations, and
curated materials from the Active Inference Institute video library. Read
[`README.md`](README.md) and [`docs/`](docs/README.md) first.

## Entry points

- **Machine:** [`INDEX.json`](INDEX.json) — every item, its videos, and paths. Start here.
- **Human:** [`INDEX.md`](INDEX.md), [`README.md`](README.md).
- **Content:** [`data/video/activeinferenceinstitute/`](data/video/activeinferenceinstitute/).
- **Schema/docs:** [`docs/`](docs/README.md) (`SCHEMA.md`, `ORGANIZATION.md`, `PIPELINE.md`, `OPERATIONS.md`).
- **YouTube:** [channel handoff and public ingest review](docs/youtube/HANDOFF.md).
- **Open work:** [`TO-DO.md`](TO-DO.md) — scoped improvement list (docs pass 2026-08-02, refreshed pass 4 2026-11-12).

## Rules for agents

- This repo is **generated** by
  [Journal-Utilities](https://github.com/ActiveInferenceInstitute/Journal_Utilities)
  (`scripts/refactor_journal.py`, `scripts/download_channel.py`). Prefer changing the
  generator over hand-editing derived files (`metadata.json`, `transcript.txt`,
  `INDEX.*`); hand edits are overwritten on the next run.
- **Per-item schema is fixed** — see [`docs/SCHEMA.md`](docs/SCHEMA.md). Keep `metadata.json`
  the single source of truth per item.
- **Audio is off `main`** — it lives on the `audio-64k` GitHub release (`data/audio-manifest.tsv`, `scripts/fetch_audio.sh`). Never commit `*.m4a`/audio
  to `main`. Frame captures and raw ASR dumps that no note links to go to the `curated-assets-v1`
  release (`data/release-manifest.tsv`, `scripts/fetch_release_assets.sh`), not to `main`.
- **Generator-owned raw layers are off `main`** — `transcript.json`, `captions/**/*.srt`,
  `translations/**/*.srt`, and legacy `assets/csv/*.csv` are release assets listed in
  `data/raw-layers-*.tsv` and `data/release-manifest-*.tsv`. Never `git add` one; restore with
  `scripts/fetch_release_assets.sh raw` and verify with `python3 scripts/gate/raw_layers.py --journal .`.
  Three newline-named `captions/` SRTs cannot be represented in the TSV contract and stay tracked,
  as do hand-maintained files (`transcript.txt`, `captions/youtube_captions.txt`, `metadata.json`,
  notes), `.simple.*` intermediates, and the 25 legacy uppercase `Translations/` SRTs.
  See [`README.md#raw-layers`](README.md#raw-layers).
- **Never commit credentials** (cookies, tokens). See the security note in `docs/PIPELINE.md`.
- Completeness invariant: every non-duplicate channel video is a part in exactly one
  canonical item; records with `duplicate_of` are deliberate secondary copies and are
  excluded from coverage reconciliation. Reconcile to `missing == 0` against the
  channel manifest.
- Generator entry points: `Journal-Utilities/scripts/enrich_metadata.py` updates the
  canonical metadata, and `Journal-Utilities/scripts/generate_journal_indexes.py`
  regenerates `INDEX.json` and `INDEX.md`; `Journal-Utilities/scripts/repair_split_transcripts.py`
  repairs merged session transcript identities when split sources are available;
  `Journal-Utilities/scripts/validate_journal.py` is the final read-only integrity gate.

## Gate

One entry point, and every arm is the exact command CI runs:

```bash
./run.sh lint    # action pins, pin-file schemas, shipped JSON
./run.sh docs    # relative links, anchors, docs index, documented pins
./run.sh identity # publishing contract: record ids and the schema digest
./run.sh fast    # derived-index check against the pinned Journal-Utilities
./run.sh full    # split transcripts, integrity gate, manifest reconciliation
./run.sh gnn     # pinned GNN conformance (network on a cold cache)
./run.sh all     # the release gate: lint, docs, identity, full, gnn
```

`lint`, `docs` and `identity` are offline. `fast` and `full` execute a fresh,
context-managed snapshot of the Journal-Utilities commit in
[`.github/journal-utilities-pin.json`](.github/journal-utilities-pin.json).
`--utilities PATH` supplies Git objects, never executable working-tree bytes:
HEAD may differ, but the exact commit must exist. A `.gate-pin` stamp alone is
insufficient; caller bytes are preserved and the snapshot is removed on exit.
An invalid explicit source fails without acquisition; default cold acquisition
can need network. `all` validates every option before running arms, then stops
at the first nonzero result in lint/docs/identity/full/gnn order. Its `--utilities`
option goes only to `full`, and `--cold` only to `gnn`.
There is no `types` arm: this repository ships no typed source. Never
add a command to a workflow without adding the same command to
[`scripts/gate/cli.py`](scripts/gate/cli.py).

See [`docs/OPERATIONS.md`](docs/OPERATIONS.md) for every workflow, pin and arm.

## Layout

`data/<type>/<source>/<Series>/<item>/` + `docs/` + top-level `INDEX.*`. See
[`docs/reference/ORGANIZATION.md`](docs/reference/ORGANIZATION.md).
