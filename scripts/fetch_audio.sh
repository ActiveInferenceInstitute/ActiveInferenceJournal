#!/usr/bin/env bash
# fetch_audio.sh — download the 64 kbps audio from the `audio-64k` GitHub release into the
# item folders (<item>/audio/<name>.64k.m4a, gitignored on main), checking each SHA-256.
#   scripts/fetch_audio.sh            all files (about 806 MB)
#   scripts/fetch_audio.sh <pattern>  only paths matching a grep -E pattern, e.g. BookStream_001
set -euo pipefail
cd "$(dirname "$0")/.."
base=https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/download/audio-64k

# Darwin sha256sum cannot verify GNU check files. Hash the file directly.
sha_ok() {
  local actual
  if command -v sha256sum >/dev/null 2>&1; then
    actual=$(sha256sum "$2") || return 1
  else
    actual=$(shasum -a 256 "$2") || return 1
  fi
  [ "${actual%% *}" = "$1" ]
}

# Keep the EXIT trap in the main shell. Pipeline subshells can skip it on exit.
matches=$(tail -n +2 data/audio-manifest.tsv | grep -E -- "${1:-.}")
while IFS=$'\t' read -r asset bytes sha path; do
  if [ -f "$path" ] && sha_ok "$sha" "$path"; then continue; fi
  directory=$(dirname "$path")
  mkdir -p "$directory"
  # Only this transfer owns the temporary file. Disarm cleanup after publication.
  partial=$(mktemp "$directory/.fetch_audio.XXXXXXXX")
  trap 'rm -f "$partial"' EXIT
  curl -fsSL --retry 3 -o "$partial" "$base/$asset" || exit $?
  if ! sha_ok "$sha" "$partial"; then
    echo "checksum mismatch: $asset" >&2
    exit 1
  fi
  mv "$partial" "$path" || exit $?
  trap - EXIT
  echo "fetched $path ($bytes bytes)"
done <<< "$matches"
