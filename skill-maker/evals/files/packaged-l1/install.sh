#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CURSOR_SKILLS="${HOME}/.cursor/skills"
MODE="symlink"

for arg in "$@"; do
  case "$arg" in
    --copy) MODE="copy" ;;
    --project) MODE="copy"; CURSOR_SKILLS="${PWD}/.cursor/skills" ;;
    --help|-h)
      echo "Usage: ./install.sh [--copy] [--project]"
      exit 0
      ;;
    *)
      echo "Unknown option: $arg" >&2
      exit 1
      ;;
  esac
done

SKILL="packaged-l1"
src="${SCRIPT_DIR}/${SKILL}"
dest="${CURSOR_SKILLS}/${SKILL}"
mkdir -p "${CURSOR_SKILLS}"
rm -rf "$dest"
if [[ "$MODE" == "copy" ]]; then
  cp -R "$src" "$dest"
  echo "Copied  $SKILL -> $dest"
else
  ln -sfn "$src" "$dest"
  echo "Linked  $SKILL -> $dest"
fi
echo "Done."
