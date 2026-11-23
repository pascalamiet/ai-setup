#!/usr/bin/env bash
# Scaffold a new Beamer project from the create-slides template.
#
# Usage: scaffold.sh [path] [--force]
#   path     target directory (default: documents/slides)
#   --force  allow scaffolding into a non-empty directory (existing files
#            with the same name are overwritten)
#
# Creates: slides.tex, beamerthemeAmiet.sty, Makefile, .gitignore,
#          figures/, scripts/, tables/, licenses/, build/
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE="$SKILL_DIR/template"
TARGET="documents/slides"
FORCE=0

for arg in "$@"; do
  case "$arg" in
    --force) FORCE=1 ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) TARGET="$arg" ;;
  esac
done

if [[ ! -d "$TEMPLATE" ]]; then
  echo "error: template directory not found at $TEMPLATE" >&2
  exit 1
fi

if [[ -d "$TARGET" && -n "$(ls -A "$TARGET" 2>/dev/null)" && $FORCE -eq 0 ]]; then
  echo "error: $TARGET exists and is not empty; rerun with --force to overwrite" >&2
  exit 2
fi

mkdir -p "$TARGET"
cp -R "$TEMPLATE"/. "$TARGET"/
# Shipped as 'gitignore' so the skill repo does not treat it as its own ignore file.
mv "$TARGET/gitignore" "$TARGET/.gitignore"
mkdir -p "$TARGET/build" "$TARGET/figures" "$TARGET/scripts" "$TARGET/tables"

echo "Scaffolded Beamer project in $(cd "$TARGET" && pwd)"
(cd "$TARGET" && find . -path ./build -prune -o -type f -print | sort | sed 's|^\./|  |')
echo "  build/   (LaTeX auxiliary files; run 'make' to compile)"
