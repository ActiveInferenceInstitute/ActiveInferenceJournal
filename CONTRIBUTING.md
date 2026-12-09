# Contributing to ActiveInferenceJournal

ActiveInferenceJournal is a public, source-namespaced **data repository**: transcripts,
metadata, captions, translations, and curated materials from the
[Active Inference Institute](https://www.youtube.com/@ActiveInference) video library.
All content is licensed [CC BY 4.0](LICENSE). Read
[`README.md`](README.md), [`AGENTS.md`](AGENTS.md), and [`docs/README.md`](docs/README.md)
before contributing.

## What lives here vs. in Journal-Utilities

This repo holds the *content*. The *code* that generates and validates it lives in the
separate [Journal-Utilities](https://github.com/ActiveInferenceInstitute/Journal_Utilities)
repository.

- **Hand-editable here:** `docs/` (schema, organization, pipeline), root and structural
  `README.md`/`AGENTS.md`, curated `assets/` content, `metadata.json` `sessions[]`
  (journal-owned; the enrichment script seeds but never overwrites it),
  `metadata.json` `parts[].speakers` (human speaker identifications), and
  `private_videos.json`.
- **Generated — change the generator instead:** per-item `metadata.json` core keys,
  `transcript.txt`/`transcript.json`, `captions/`, `translations/`, `INDEX.json`,
  `INDEX.md`, and the series/item `README.md` files. Hand edits to generated files are
  overwritten on the next generator run (see `AGENTS.md`).

## Rules

- **No audio on `main`.** Audio lives on the `audio-64k` GitHub release (`data/audio-manifest.tsv`).
  Never commit `*.m4a`/audio to `main`. Likewise frame captures and raw ASR dumps that no note
  links to: they go to the `curated-assets-v1` release (`data/release-manifest.tsv`).
- **No generator-owned raw layers on `main`.** `transcript.json`, `captions/**/*.srt`,
  `translations/**/*.srt`, and legacy `assets/csv/*.csv` are release assets listed in
  `data/raw-layers-*.tsv`; restore them with `scripts/fetch_release_assets.sh raw` and verify with
  `python3 scripts/gate/raw_layers.py --journal .`. Three newline-named caption SRTs cannot be
  represented in the TSV contract and stay tracked. See
  [`docs/SCHEMA.md#where-raw-layers-live`](docs/SCHEMA.md#where-raw-layers-live).
- **No credentials.** Never commit cookies, tokens, or keys. See the security note in
  [`docs/PIPELINE.md`](docs/PIPELINE.md).
- **Coverage invariant:** every non-duplicate channel video is a part in exactly one
  canonical item; `duplicate_of` records are deliberate secondary copies and are
  excluded from coverage reconciliation. Target: `missing == 0` against the channel
  manifest.
- **`metadata.json` is the single source of truth** per item — see
  [`docs/SCHEMA.md`](docs/SCHEMA.md).

## Validation

Run the gate from the repository root. Each arm is what CI runs; the workflows
call `./run.sh`, they do not carry a second copy of any command.

```bash
./run.sh lint    # workflow action pins, pin-file schemas, shipped JSON
./run.sh docs    # relative links, anchors, docs index coverage, documented pins
./run.sh identity # record identity grammar and the publishing contract digest
./run.sh fast    # derived indexes are not stale (pinned Journal-Utilities)
./run.sh full    # split transcripts, integrity gate, manifest reconciliation
./run.sh gnn     # pinned GNN conformance
./run.sh all     # everything a pull request must pass
```

`lint`, `docs` and `identity` run offline. `fast`/`full` execute a fresh,
context-managed snapshot of the Journal-Utilities revision pinned in
`.github/journal-utilities-pin.json`. `--utilities PATH` supplies Git objects
containing that commit; HEAD and dirty working-tree bytes are not executable
authority. A `.gate-pin` stamp alone is insufficient. Caller content is preserved
and the snapshot is removed on exit. Invalid explicit sources fail without
acquisition; default cold acquisition can require network.

`all` validates its complete option list before running lint, docs, identity,
full and gnn, stopping at the first nonzero result. Its `--utilities PATH` goes
only to `full`, and `--cold` only to `gnn`. See
[`docs/OPERATIONS.md`](docs/OPERATIONS.md) for each arm's limits and CI layout.

## Citation

If you use this repository in published work, cite it via the Zenodo DOI in
[`CITATION.cff`](CITATION.cff) (also shown as the badge in `README.md`).
