# data/

Root of all journal content, organized by **type** then **source**:

```
data/video/<source>/      # video-derived content (transcripts, metadata, captions, …)
data/<other-type>/<source>/   # future non-video sources (papers, datasets, …)
```

Currently: [`video/activeinferenceinstitute/`](video/activeinferenceinstitute/) — the
Active Inference Institute YouTube channel.

See [`../docs/reference/ORGANIZATION.md`](../docs/reference/ORGANIZATION.md) for the full namespace model and
[`../docs/SCHEMA.md`](../docs/SCHEMA.md) for the per-item schema. Machine index:
[`../INDEX.json`](../INDEX.json).

## Raw layers

Most generated raw files are not in git. Their exact inventory is these tracked manifests:

| Layer | Release tag | Manifest |
| --- | --- | --- |
| `transcript.json` over 1 MiB | `raw-transcripts-v1` | [`raw-layers-raw-transcripts-v1.tsv`](raw-layers-raw-transcripts-v1.tsv) |
| `transcript.json` up to 1 MiB, `captions/**/*.srt`, `translations/**/*.srt`, `assets/csv/*.csv` | `2026-12-09` | [`raw-layers-2026-12-09.tsv`](raw-layers-2026-12-09.tsv) |

The matching `release-manifest-<tag>.tsv` records each tarball's digest. Restore with
`../scripts/fetch_release_assets.sh raw`; verify without downloading with
`python3 scripts/gate/raw_layers.py --journal .` from the repository root. `transcript.txt`,
`captions/youtube_captions.txt`, `metadata.json`, curated `assets/` siblings and `.simple.*`
intermediates stay tracked. Three newline-named `captions/` SRTs also stay tracked because the
TSV path contract cannot represent them. See
[`../docs/SCHEMA.md#where-raw-layers-live`](../docs/SCHEMA.md#where-raw-layers-live).
