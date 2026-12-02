#!/usr/bin/env bash
set -euo pipefail

OUT_DIR="${1:-dist}"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

mkdir -p "$OUT_DIR" "$STAGE/benchtable"

# Flat CTAN layout per https://www.ctan.org/help/upload-pkg
cp "$REPO_ROOT/README.md"      "$STAGE/benchtable/README.md"
cp "$REPO_ROOT/CHANGES.md"     "$STAGE/benchtable/CHANGES.md"
cp "$REPO_ROOT/benchtable.sty" "$STAGE/benchtable/benchtable.sty"
cp "$REPO_ROOT/benchtable.tex" "$STAGE/benchtable/benchtable.tex"
cp "$REPO_ROOT/benchtable.pdf" "$STAGE/benchtable/benchtable.pdf"

# Normalize permissions (world-readable 0644 files, 0755 dir) and LF endings
chmod 0755 "$STAGE/benchtable"
chmod 0644 "$STAGE/benchtable/"*

# Pack with info-zip (-r) from stage root so archive contains top-level benchtable/
OUT_ZIP="$(cd "$OUT_DIR" && pwd)/benchtable.zip"
rm -f "$OUT_ZIP"
(cd "$STAGE" && zip -q -r "$OUT_ZIP" benchtable)
echo "Built $OUT_ZIP ($(stat -c%s "$OUT_ZIP") bytes)"
