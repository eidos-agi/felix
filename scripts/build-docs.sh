#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
version="$(tr -d '[:space:]' < "$root/docs-site/VERSION")"
bundle="$root/docs-site/versions/$version"
release="$root/docs-site/public/$version/index.html"

command -v okflify >/dev/null || { echo "okflify is required" >&2; exit 1; }
test -d "$bundle" || { echo "missing bundle: $bundle" >&2; exit 1; }

mkdir -p "$(dirname "$release")"
okflify "$bundle" -o "$release"
cp "$release" "$root/docs-site/public/index.html"

echo "Felix docs $version -> docs-site/public"
