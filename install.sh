#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CURSOR_SKILLS="${HOME}/.cursor/skills"
KIRO_SKILLS="${HOME}/.kiro/skills"
CLAUDE_SKILLS="${HOME}/.claude/skills"
CODEX_SKILLS="${HOME}/.agents/skills"
LOCAL_BIN="${HOME}/.local/bin"

MODE="symlink"
TARGET="cursor"
SKIP_BIN=0
PROJECT_SKILLS=""

for arg in "$@"; do
  case "$arg" in
    --copy)   MODE="copy" ;;
    --kiro)   TARGET="kiro" ;;
    --claude) TARGET="claude" ;;
    --codex)  TARGET="codex" ;;
    --project)
      TARGET="project"
      PROJECT_SKILLS="${PWD}/.cursor/skills"
      MODE="copy"
      ;;
    --no-bin) SKIP_BIN=1 ;;
    --help|-h)
      echo "Usage: ./install.sh [--copy] [--project] [--kiro] [--claude] [--codex] [--no-bin]"
      echo ""
      echo "  (default)  Symlink skill to ~/.cursor/skills"
      echo "  --copy     Copy skill to target skills directory"
      echo "  --project  Copy into ./.cursor/skills (repo-local)"
      echo "  --kiro     Install to ~/.kiro/skills (always copies)"
      echo "  --claude   Copy skill tree to ~/.claude/skills"
      echo "  --codex    Copy to ~/.agents/skills"
      echo "  --no-bin   Skip installing CLI to ~/.local/bin/skill-maker"
      exit 0
      ;;
    *)
      echo "Unknown option: $arg" >&2
      exit 1
      ;;
  esac
done

if [[ "$TARGET" == "kiro" || "$TARGET" == "project" ]]; then
  MODE="copy"
fi

SKILLS=(skill-maker)

install_skills() {
  local skills_dir="$1"
  mkdir -p "$skills_dir"
  for skill in "${SKILLS[@]}"; do
    local src="${SCRIPT_DIR}/${skill}"
    local dest="${skills_dir}/${skill}"
    if [[ ! -d "$src" ]]; then
      echo "Missing: $src" >&2
      exit 1
    fi
    if [[ -e "$dest" || -L "$dest" ]]; then
      rm -rf "$dest"
    fi
    if [[ "$MODE" == "copy" ]]; then
      cp -R "$src" "$dest"
      echo "Copied  $skill -> $dest"
    else
      ln -sfn "$src" "$dest"
      echo "Linked  $skill -> $dest"
    fi
  done
}

install_bin() {
  local src="${SCRIPT_DIR}/bin/skill-maker"
  local dest="${LOCAL_BIN}/skill-maker"
  if [[ ! -f "$src" ]]; then
    echo "Missing CLI wrapper: $src" >&2
    exit 1
  fi
  chmod +x "$src"
  mkdir -p "$LOCAL_BIN"
  ln -sfn "$src" "$dest"
  echo "Linked  CLI -> $dest"
  if [[ ":$PATH:" != *":${LOCAL_BIN}:"* ]]; then
    echo ""
    echo "Note: ${LOCAL_BIN} is not on PATH. Add this to your shell rc:"
    echo "  export PATH=\"\$HOME/.local/bin:\$PATH\""
  fi
}

case "$TARGET" in
  claude) MODE="copy"; install_skills "$CLAUDE_SKILLS" ;;
  codex)  MODE="copy"; install_skills "$CODEX_SKILLS" ;;
  kiro)   install_skills "$KIRO_SKILLS" ;;
  project) install_skills "$PROJECT_SKILLS" ;;
  *)      install_skills "$CURSOR_SKILLS" ;;
esac

if [[ "$SKIP_BIN" -eq 0 && "$TARGET" != "project" ]]; then
  install_bin
fi

echo ""
case "$TARGET" in
  claude) echo "Done. Restart Claude Code or start a new agent chat." ;;
  kiro)   echo "Done. Restart Kiro or start a new agent chat." ;;
  codex)  echo "Done. Restart Codex agent to pick up skills." ;;
  project) echo "Done. Project skills at ${PROJECT_SKILLS}. Start a new agent chat." ;;
  *)      echo "Done. Restart Cursor or start a new agent chat." ;;
esac
echo "Try: skill-maker doctor && skill-maker qc --skill-dir skill-maker --ship --package-root ."
