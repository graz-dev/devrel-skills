#!/usr/bin/env bash
# Package a skill folder as a .zip for upload to Claude (Customize > Skills > Upload).
# Usage: scripts/package-skill.sh visuals-generator
set -euo pipefail
SKILL="${1:?skill name}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$ROOT/plugins/devrel-skills/skills/$SKILL"
[ -f "$SRC/SKILL.md" ] || { echo "No SKILL.md in $SRC"; exit 1; }
mkdir -p "$ROOT/dist"
rm -f "$ROOT/dist/$SKILL.zip"
( cd "$(dirname "$SRC")" && zip -qr "$ROOT/dist/$SKILL.zip" "$SKILL" -x '*/__pycache__/*' '*.pyc' '*/.DS_Store' )
echo "dist/$SKILL.zip"
