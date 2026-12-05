#!/usr/bin/env bash
# Install the get-to-the-point skill into Claude Code and build the claude.ai upload package.
#
#   ./install.sh
#
# 1. Copies get-to-the-point/ to ~/.claude/skills/get-to-the-point/ (evals/ and build litter left out).
# 2. If ~/.config/get-to-the-point/voice.md exists (or GTTP_VOICE names a file), installs it in
#    place of the default references/voice.md, so a personal voice guide stays out of the repo.
# 3. If skill-creator is found, validates the installed copy with its quick_validate.py and builds
#    dist/get-to-the-point.skill from the installed copy with its package_skill.py.
#
# The skill-creator scripts need PyYAML. Set SKILL_PYTHON to an interpreter that has it, or the
# script tries python3 and then each pyenv version. Set SKILL_CREATOR to the skill-creator folder
# if it is not found under ~/.claude/skills.
set -euo pipefail

NAME="get-to-the-point"
REPO="$(cd "$(dirname "$0")" && pwd)"
SRC="$REPO/$NAME"
DEST="${GTTP_DEST:-$HOME/.claude/skills/$NAME}"
VOICE="${GTTP_VOICE:-$HOME/.config/$NAME/voice.md}"
DIST="$REPO/dist"

# rsync --delete empties whatever DEST names, so only ever point it at a get-to-the-point folder.
[ "$(basename "$DEST")" = "$NAME" ] || {
  echo "error: refusing to install into $DEST (folder name must be $NAME)" >&2; exit 1; }
[ -f "$SRC/SKILL.md" ] || { echo "error: $SRC/SKILL.md not found" >&2; exit 1; }

echo "Installing $SRC -> $DEST"
mkdir -p "$DEST"
rsync -a --delete --exclude evals/ --exclude __pycache__/ --exclude .DS_Store "$SRC/" "$DEST/"

if [ -f "$VOICE" ]; then
  echo "Using personal voice guide $VOICE"
  cp "$VOICE" "$DEST/references/voice.md"
fi

SKILL_CREATOR="${SKILL_CREATOR:-}"
if [ -z "$SKILL_CREATOR" ]; then
  found="$(find "$HOME/.claude/skills" "$HOME/.claude/plugins" -type f -path '*/skill-creator/scripts/package_skill.py' 2>/dev/null | head -n 1 || true)"
  [ -n "$found" ] && SKILL_CREATOR="$(dirname "$(dirname "$found")")"
fi
if [ -z "$SKILL_CREATOR" ] || [ ! -f "$SKILL_CREATOR/scripts/package_skill.py" ]; then
  echo
  echo "Installed: $DEST"
  echo "skill-creator not found, so validation and the claude.ai package were skipped (set SKILL_CREATOR)."
  exit 0
fi

PY=""
for cand in "${SKILL_PYTHON:-}" python3 "$HOME"/.pyenv/versions/*/bin/python3; do
  [ -n "$cand" ] || continue
  if "$cand" -c 'import yaml' >/dev/null 2>&1; then PY="$cand"; break; fi
done
[ -n "$PY" ] || {
  echo "error: no Python with PyYAML found; install it (pip install pyyaml) or set SKILL_PYTHON" >&2
  exit 1; }

echo "Validating the installed copy"
"$PY" "$SKILL_CREATOR/scripts/quick_validate.py" "$DEST"

echo "Packaging for claude.ai"
mkdir -p "$DIST"
(cd "$SKILL_CREATOR" && "$PY" -m scripts.package_skill "$DEST" "$DIST")

echo
echo "Installed: $DEST"
echo "Package:   $DIST/$NAME.skill"
