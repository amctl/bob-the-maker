#!/usr/bin/env bash
set -euo pipefail

DEFAULT_REPO="https://github.com/amctl/bob-the-maker.git"
SKILLS=(setup gate build persona-review)

MODE="global"
HARNESS=""
COPY_MODE=0
FORCE=0
UPDATE_MODE=0
SOURCE="${BOB_REPO_URL:-$DEFAULT_REPO}"
WITH_COMPANIONS=""

usage() {
  cat <<'EOF'
Install Bob the Maker skills (setup, gate, build, persona-review) without Node or Bun.

Usage: install.sh [options]
  --global                Install into user-global harness dirs (default)
  --project               Install into ./.agents/skills in the current project
  --harness NAME          Target harness: gemini | claude | agents | all
  --update                Update an existing Bob install (preserves symlinks or copies)
  --with-companions       Also install default companions (mattpocock,impeccable)
  --with LIST             Comma-separated companions: mattpocock,impeccable,superpowers,all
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
    --with-companions) WITH_COMPANIONS="mattpocock,impeccable"; shift ;;
    --with)
      [[ $# -ge 2 ]] || { echo "Error: --with requires a value." >&2; exit 2; }
      WITH_COMPANIONS="$2"; shift 2 ;;
    --copy) COPY_MODE=1; shift ;;
    --force) FORCE=1; shift ;;
    --update) UPDATE_MODE=1; shift ;;
    --source)
      [[ $# -ge 2 ]] || { echo "Error: --source requires a value." >&2; exit 2; }
      SOURCE="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Error: unknown option '$1' (see --help)." >&2; exit 2 ;;
  esac
done

companion_source() {
  case "$1" in
    mattpocock) printf '%s\n' "${BOB_MATTPOCOCK_URL:-https://github.com/mattpocock/skills.git}" ;;
    impeccable) printf '%s\n' "${BOB_IMPECCABLE_URL:-https://github.com/pbakaus/impeccable.git}" ;;
    superpowers) printf '%s\n' "${BOB_SUPERPOWERS_URL:-https://github.com/obra/superpowers.git}" ;;
    *) echo "Error: invalid companion '$1' (expected mattpocock|impeccable|superpowers|all)." >&2; exit 2 ;;
  esac
}

companion_hint() {
  case "$1" in
    mattpocock) printf '%s\n' "npx skills@latest add mattpocock/skills" ;;
    impeccable) printf '%s\n' "npx impeccable install" ;;
    superpowers) printf '%s\n' "Claude Code: /plugin install superpowers@superpowers-marketplace" ;;
  esac
}

COMPANION_LIST=()
if [[ -n "$WITH_COMPANIONS" ]]; then
  IFS=',' read -ra RAW_COMPANIONS <<< "$WITH_COMPANIONS"
  for c in "${RAW_COMPANIONS[@]}"; do
    if [[ "$c" == "all" ]]; then
      COMPANION_LIST=(mattpocock impeccable superpowers)
      break
    elif [[ -n "$c" ]]; then
      companion_source "$c" >/dev/null
      COMPANION_LIST+=("$c")
    fi
  done
fi

resolve_git_repo() {
  local src="$1" cache_rel="$2" marker_rel="${3:-}" err_hint="${4:-}"
  if [[ -d "$src" && ( -z "$marker_rel" || -f "$src/$marker_rel" ) ]]; then
    (cd "$src" && pwd -P)
    return 0
  fi

  command -v git >/dev/null 2>&1 || {
    echo "Error: git is required to install from '$src'." >&2
    exit 1
  }

  local cache_root="${XDG_DATA_HOME:-$HOME/.local/share}"
  local cache_dir="$cache_root/$cache_rel"
  mkdir -p "$(dirname "$cache_dir")"

  if [[ -d "$cache_dir/.git" ]]; then
    local current_origin
    current_origin="$(git -C "$cache_dir" remote get-url origin 2>/dev/null || true)"
    if [[ "$current_origin" == "$src" ]]; then
      if ! git -C "$cache_dir" pull --ff-only --quiet 2>/dev/null; then
        echo "Error: failed updating cached repo at '$cache_dir'${err_hint:+ (fallback: $err_hint)}." >&2
        exit 1
      fi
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

  if ! git clone --depth 1 --quiet "$src" "$cache_dir" 2>/dev/null; then
    rm -rf "$cache_dir"
    echo "Error: failed fetching '$src'${err_hint:+ (try: $err_hint)}." >&2
    exit 1
  fi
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

read_version() {
  local manifest="$1/.claude-plugin/marketplace.json"
  [[ -f "$manifest" ]] || return 0
  sed -nE 's/.*"version"[[:space:]]*:[[:space:]]*"([^"]+)".*/\1/p' "$manifest" | head -n 1
}

is_bob_copy() {
  local dest="$1"
  [[ -d "$dest" && -f "$dest/SKILL.md" ]] && grep -qE 'Bob the Maker|build-vs-buy|T0/T1/T2|Persona Review' "$dest/SKILL.md"
}

install_skill() {
  local src="$1" dest="$2"
  local use_copy="$COPY_MODE"
  if [[ -L "$dest" ]]; then
    rm -f "$dest"
  elif [[ -e "$dest" ]]; then
    if [[ "$FORCE" -eq 1 ]]; then
      rm -rf "$dest"
    elif [[ "$UPDATE_MODE" -eq 1 ]] && is_bob_copy "$dest"; then
      rm -rf "$dest"
      use_copy=1
    else
      echo "Error: refusing to overwrite existing non-symlink '$dest' (re-run with --force to replace)." >&2
      exit 1
    fi
  fi

  if [[ "$use_copy" -eq 1 ]]; then
    cp -R "$src" "$dest"
  else
    ln -s "$src" "$dest" 2>/dev/null || cp -R "$src" "$dest"
  fi
}

install_companion() {
  local name="$1"
  local comp_src comp_hint comp_dir
  comp_src="$(companion_source "$name")"
  comp_hint="$(companion_hint "$name")"
  comp_dir="$(resolve_git_repo "$comp_src" "bob-companions/$name" "" "$comp_hint")"

  local skill_files=()
  for root in "$comp_dir/skills" "$comp_dir/.claude/skills" "$comp_dir/.agents/skills"; do
    if [[ -d "$root" ]]; then
      while IFS= read -r -d '' sf; do
        skill_files+=("$sf")
      done < <(find "$root" -name "SKILL.md" -print0 | sort -z)
    fi
  done

  if [[ "${#skill_files[@]}" -eq 0 ]]; then
    if [[ "$name" == "impeccable" ]] && command -v npx >/dev/null 2>&1; then
      npx --yes impeccable install
      return 0
    fi
    echo "Error: '$name' has no prebuilt SKILL.md files in '$comp_dir' (try: $comp_hint)." >&2
    exit 1
  fi

  local count=0 sf src_skill skill_name dest_skill
  for target_dir in "${TARGETS[@]}"; do
    count=0
    for sf in "${skill_files[@]}"; do
      src_skill="$(dirname "$sf")"
      skill_name="$(basename "$src_skill")"
      dest_skill="$target_dir/$skill_name"
      install_skill "$src_skill" "$dest_skill"
      [[ -f "$dest_skill/SKILL.md" ]] || { echo "Error: verification failed for '$dest_skill/SKILL.md'." >&2; exit 1; }
      count=$((count + 1))
    done
    echo "Installed $count $name skills to $target_dir"
  done
}

OLD_VERSION="$(read_version "${XDG_DATA_HOME:-$HOME/.local/share}/bob-the-maker")"
REPO_DIR="$(resolve_git_repo "$SOURCE" "bob-the-maker" "skills/setup/SKILL.md")"
NEW_VERSION="$(read_version "$REPO_DIR")"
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

if [[ "${#COMPANION_LIST[@]}" -gt 0 ]]; then
  for comp in "${COMPANION_LIST[@]}"; do
    install_companion "$comp"
  done
fi

if [[ "$UPDATE_MODE" -eq 1 && -n "$NEW_VERSION" ]]; then
  if [[ -n "$OLD_VERSION" && "$OLD_VERSION" != "$NEW_VERSION" ]]; then
    echo "Updated Bob the Maker ($OLD_VERSION -> $NEW_VERSION). Existing configs stay compatible; run /setup only if opting into new features."
  else
    echo "Bob the Maker is up to date ($NEW_VERSION). Next: run /setup only if opting into new features."
  fi
elif [[ "$MODE" == "project" ]]; then
  echo "Installed in ./.agents/skills. Next: run /setup in this project."
else
  echo "Installed globally once. Next: run /setup in each project."
fi
