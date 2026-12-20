#!/usr/bin/env bash
set -euo pipefail

DEFAULT_REPO="https://github.com/amctl/bob-the-maker.git"
SKILLS=(setup gate build persona-review)

MODE="global"
HARNESS=""
COPY_MODE=0
FORCE=0
SOURCE="${BOB_REPO_URL:-$DEFAULT_REPO}"

usage() {
  cat <<'EOF'
Install Bob the Maker skills (setup, gate, build, persona-review) without Node or Bun.

Usage: install.sh [options]
  --global                Install into user-global harness dirs (default)
  --project               Install into ./.agents/skills in the current project
  --harness NAME          Target harness: gemini | claude | agents | all
  --copy                  Copy skill directories instead of symlinking
  --force                 Overwrite existing non-symlink directories at destination
  --source PATH_OR_URL    Local repo path or git URL (default: GitHub main repo)
  -h, --help              Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --global) MODE="global"; shift ;;
    --project) MODE="project"; shift ;;
    --harness)
      [[ $# -ge 2 ]] || { echo "Error: --harness requires a value." >&2; exit 2; }
      case "$2" in
        gemini|claude|agents|all) HARNESS="$2" ;;
        *) echo "Error: invalid --harness '$2' (expected gemini|claude|agents|all)." >&2; exit 2 ;;
      esac
      shift 2 ;;
    --copy) COPY_MODE=1; shift ;;
    --force) FORCE=1; shift ;;
    --source)
      [[ $# -ge 2 ]] || { echo "Error: --source requires a value." >&2; exit 2; }
      SOURCE="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Error: unknown option '$1' (see --help)." >&2; exit 2 ;;
  esac
done

resolve_source_repo() {
  if [[ -d "$SOURCE" && -f "$SOURCE/skills/setup/SKILL.md" ]]; then
    (cd "$SOURCE" && pwd -P)
    return 0
  fi

  command -v git >/dev/null 2>&1 || {
    echo "Error: git is required to install from '$SOURCE'." >&2
    exit 1
  }

  local cache_root="${XDG_DATA_HOME:-$HOME/.local/share}"
  local cache_dir="$cache_root/bob-the-maker"
  mkdir -p "$cache_root"

  if [[ -d "$cache_dir/.git" ]]; then
    local current_origin
    current_origin="$(git -C "$cache_dir" remote get-url origin 2>/dev/null || true)"
    if [[ "$current_origin" == "$SOURCE" ]]; then
      git -C "$cache_dir" pull --ff-only --quiet || {
        echo "Error: failed updating cached repo at '$cache_dir'." >&2
        exit 1
      }
      printf '%s\n' "$cache_dir"
      return 0
    fi
    rm -rf "$cache_dir"
  elif [[ -e "$cache_dir" ]]; then
    [[ "$FORCE" -eq 1 ]] || {
      echo "Error: '$cache_dir' already exists and is not a git repo (use --force to replace)." >&2
      exit 1
    }
    rm -rf "$cache_dir"
  fi

  git clone --depth 1 --quiet "$SOURCE" "$cache_dir"
  printf '%s\n' "$cache_dir"
}

resolve_targets() {
  if [[ "$MODE" == "project" ]]; then
    printf '%s\n' "$PWD/.agents/skills"
    return 0
  fi

  case "$HARNESS" in
    gemini) printf '%s\n' "$HOME/.gemini/config/skills"; return 0 ;;
    claude) printf '%s\n' "$HOME/.claude/skills"; return 0 ;;
    agents) printf '%s\n' "$HOME/.agents/skills"; return 0 ;;
    all)
      printf '%s\n' "$HOME/.gemini/config/skills" "$HOME/.claude/skills" "$HOME/.agents/skills"
      return 0 ;;
    "") ;;
    *) echo "Error: invalid --harness '$HARNESS' (expected gemini|claude|agents|all)." >&2; exit 2 ;;
  esac

  local found=0
  for candidate in "$HOME/.gemini/config/skills" "$HOME/.claude/skills" "$HOME/.agents/skills"; do
    if [[ -d "$candidate" ]]; then
      printf '%s\n' "$candidate"
      found=1
    fi
  done
  if [[ "$found" -eq 0 ]]; then
    printf '%s\n' "$HOME/.agents/skills"
  fi
}

install_skill() {
  local src="$1" dest="$2"
  if [[ -L "$dest" ]]; then
    rm -f "$dest"
  elif [[ -e "$dest" ]]; then
    if [[ "$FORCE" -eq 1 ]]; then
      rm -rf "$dest"
    else
      echo "Error: refusing to overwrite existing non-symlink '$dest' (re-run with --force to replace)." >&2
      exit 1
    fi
  fi

  if [[ "$COPY_MODE" -eq 1 ]]; then
    cp -R "$src" "$dest"
  else
    ln -s "$src" "$dest" 2>/dev/null || cp -R "$src" "$dest"
  fi
}

REPO_DIR="$(resolve_source_repo)"
TARGET_RAW="$(resolve_targets)"
TARGETS=()
while IFS= read -r line; do
  [[ -n "$line" ]] && TARGETS+=("$line")
done <<< "$TARGET_RAW"

for target_dir in "${TARGETS[@]}"; do
  mkdir -p "$target_dir"
  for skill in "${SKILLS[@]}"; do
    src_skill="$REPO_DIR/skills/$skill"
    dest_skill="$target_dir/$skill"
    [[ -f "$src_skill/SKILL.md" ]] || { echo "Error: missing source skill '$src_skill/SKILL.md'." >&2; exit 1; }
    install_skill "$src_skill" "$dest_skill"
    [[ -f "$dest_skill/SKILL.md" ]] || { echo "Error: verification failed for '$dest_skill/SKILL.md'." >&2; exit 1; }
  done
  echo "Installed 4 skills to $target_dir"
done

echo "Next: run /setup in your project."
