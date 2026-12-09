#!/usr/bin/env bash
# fetch_release_assets.sh — restore release-hosted files to their tracked paths.
#
#   scripts/fetch_release_assets.sh                  curated frame captures and raw ASR dumps
#   scripts/fetch_release_assets.sh curated [PATTERN] same, only paths matching grep -E PATTERN
#   scripts/fetch_release_assets.sh raw [PATTERN]     raw layers: transcript.json, caption and
#                                                    translation .srt, legacy assets/csv .csv
#   scripts/fetch_release_assets.sh all [PATTERN]     both groups
#
# Curated assets (data/release-manifest.tsv) are one file per release asset. Raw
# layers (data/release-manifest-<tag>.tsv plus data/raw-layers-<tag>.tsv) are
# per-layer tarballs: the bundle digest is checked before extraction and every
# member digest is checked before it replaces the file. Files already present
# with the right digest are skipped; a mismatch stops without touching the tree.
# See README.md ("Branches and audio") and docs/SCHEMA.md ("Where raw layers live").
set -euo pipefail
cd "$(dirname "$0")/.."

BASE=https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/download
MODE=curated
if [ "${1:-}" = "curated" ] || [ "${1:-}" = "raw" ] || [ "${1:-}" = "all" ]; then
  MODE=$1
  shift
fi
PATTERN="${1:-.}"

sha_ok() { # sha_ok <sha256> <path>
  # Compare a computed digest instead of `sha256sum -c`: stock macOS
  # /sbin/sha256sum has no check mode, while GNU and shasum both hash files.
  local actual
  if command -v sha256sum >/dev/null 2>&1; then
    actual=$(sha256sum "$2") || return 1
  else
    actual=$(shasum -a 256 "$2") || return 1
  fi
  [ "${actual%% *}" = "$1" ]
}

fetch_curated() {
  local asset bytes sha path
  while IFS=$'\t' read -r asset bytes sha path; do
    if [ -f "$path" ] && sha_ok "$sha" "$path"; then continue; fi
    mkdir -p "$(dirname "$path")"
    curl -fsSL --retry 3 -o "$path.part" "$BASE/curated-assets-v1/$asset"
    if ! sha_ok "$sha" "$path.part"; then
      echo "checksum mismatch: $asset" >&2
      rm -f "$path.part"
      exit 1
    fi
    mv "$path.part" "$path"
    echo "fetched $path ($bytes bytes)"
  done < <(tail -n +2 data/release-manifest.tsv | grep -E -- "$PATTERN")
}

RAW_TMP=""
RAW_FILES=0
cleanup() { [ -z "$RAW_TMP" ] || rm -rf "$RAW_TMP"; }
trap cleanup EXIT

fetch_raw_asset() { # fetch_raw_asset <tag> <layer-manifest> <asset> <bytes> <sha> <root>
  local tag=$1 layers=$2 asset=$3 bytes=$4 sha=$5 root=$6
  local selected layer member_asset size member_sha path src member
  selected=$(awk -F'\t' -v asset="$asset" -v pattern="$PATTERN" \
    'NR > 1 && $2 == asset && $5 ~ pattern { print }' "$layers")
  [ -n "$selected" ] || return 0

  local present=1
  while IFS=$'\t' read -r layer member_asset size member_sha path; do
    if ! { [ -f "$path" ] && sha_ok "$member_sha" "$path"; }; then
      present=0
      break
    fi
  done <<<"$selected"
  [ "$present" = 1 ] && return 0

  local cache=.release-cache/raw-layers/$tag
  local bundle=$cache/$asset
  mkdir -p "$cache"
  if [ -f "$bundle" ] && ! sha_ok "$sha" "$bundle"; then rm -f "$bundle"; fi
  if [ ! -f "$bundle" ]; then
    echo "downloading $tag/$asset ($bytes bytes)"
    curl -fsSL --retry 3 -o "$bundle.part" "$BASE/$tag/$asset"
    if ! sha_ok "$sha" "$bundle.part"; then
      echo "checksum mismatch: $asset" >&2
      rm -f "$bundle.part"
      exit 1
    fi
    mv "$bundle.part" "$bundle"
  fi
  if tar -tzf "$bundle" | grep -E '(^/|(^|/)\.\.(/|$))' >/dev/null; then
    echo "unsafe member path in $asset" >&2
    exit 1
  fi

  RAW_TMP=$(mktemp -d "$cache/extract.XXXXXX")
  tar -xzf "$bundle" -C "$RAW_TMP"
  local restored=0
  while IFS=$'\t' read -r layer member_asset size member_sha path; do
    member=$path
    if [ "$root" != "." ]; then member=${path#"$root"/}; fi
    src=$RAW_TMP/$member
    if [ ! -f "$src" ]; then
      echo "bundle $asset is missing member: $path" >&2
      exit 1
    fi
    if ! sha_ok "$member_sha" "$src"; then
      echo "checksum mismatch: $path" >&2
      exit 1
    fi
    mkdir -p "$(dirname "$path")"
    mv -f "$src" "$path"
    restored=$((restored + 1))
    RAW_FILES=$((RAW_FILES + 1))
  done <<<"$selected"
  rm -rf "$RAW_TMP"
  RAW_TMP=""
  if [ "${KEEP_RELEASE_BUNDLES:-0}" != "1" ]; then rm -f "$bundle"; fi
  echo "restored $asset: $restored member(s) into $root"
}

fetch_raw() {
  local release tag layers found=0 asset bytes sha root
  for release in data/release-manifest-*.tsv; do
    [ -e "$release" ] || continue
    found=1
    tag=${release#data/release-manifest-}
    tag=${tag%.tsv}
    layers=data/raw-layers-$tag.tsv
    if [ ! -f "$layers" ]; then
      echo "missing layer manifest for $release: $layers" >&2
      exit 1
    fi
    while IFS=$'\t' read -r asset bytes sha root; do
      fetch_raw_asset "$tag" "$layers" "$asset" "$bytes" "$sha" "$root"
    done < <(tail -n +2 "$release")
  done
  if [ "$found" = 0 ]; then
    echo "no data/release-manifest-<tag>.tsv found" >&2
    exit 1
  fi
  echo "raw layers: $RAW_FILES file(s) restored"
}

case "$MODE" in
  curated) fetch_curated ;;
  raw) fetch_raw ;;
  all) fetch_curated; fetch_raw ;;
esac
