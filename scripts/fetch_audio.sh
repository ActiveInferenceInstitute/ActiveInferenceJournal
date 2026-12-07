#!/usr/bin/env bash
# fetch_audio.sh — download the 64 kbps audio from the `audio-64k` GitHub release into the
# item folders (<item>/audio/<name>.64k.m4a, gitignored on main), checking each SHA-256.
#   scripts/fetch_audio.sh            all files (about 806 MB)
#   scripts/fetch_audio.sh <pattern>  only paths matching a grep -E pattern, e.g. BookStream_001
set -euo pipefail
cd "$(dirname "$0")/.."
base=https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/download/audio-64k
n=0
tail -n +2 data/audio-manifest.tsv | grep -E -- "${1:-.}" | while IFS=$'\t' read -r asset bytes sha path; do
  if [ -f "$path" ] && echo "$sha  $path" | sha256sum -c --status; then continue; fi
  mkdir -p "$(dirname "$path")"
  curl -fsSL --retry 3 -o "$path.part" "$base/$asset"
  echo "$sha  $path.part" | sha256sum -c --status || { echo "checksum mismatch: $asset" >&2; rm -f "$path.part"; exit 1; }
  mv "$path.part" "$path"; n=$((n + 1)); echo "fetched $path"
done
