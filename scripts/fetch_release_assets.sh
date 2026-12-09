#!/usr/bin/env bash
# fetch_release_assets.sh — download the curated frame captures (<item>/assets/images/*.png) and raw
# ASR dumps (<item>/assets/notes/*.json) from the `curated-assets-v1` GitHub release into their
# original paths, checking each SHA-256 against data/release-manifest.tsv (935 files, about 871 MB).
#   scripts/fetch_release_assets.sh            all files
#   scripts/fetch_release_assets.sh <pattern>  only paths matching a grep -E pattern, e.g. MorphStream_001
set -euo pipefail
cd "$(dirname "$0")/.."
base=https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/download/curated-assets-v1
tail -n +2 data/release-manifest.tsv | grep -E -- "${1:-.}" | while IFS=$'\t' read -r asset bytes sha path; do
  if [ -f "$path" ] && echo "$sha  $path" | sha256sum -c --status; then continue; fi
  mkdir -p "$(dirname "$path")"
  curl -fsSL --retry 3 -o "$path.part" "$base/$asset"
  echo "$sha  $path.part" | sha256sum -c --status || { echo "checksum mismatch: $asset" >&2; rm -f "$path.part"; exit 1; }
  mv "$path.part" "$path"; echo "fetched $path"
done
