#!/usr/bin/env bash
# Runpod setup for official MiniMax H3 Image only; does not start ComfyUI.
# Review https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE before downloading.
set -euo pipefail
trap 'printf "\n[ERROR] setup failed at line %s. Fix the error above and rerun.\n" "$LINENO" >&2' ERR

BASE_DIR='/workspace/runpod-slim'
REPO_DIR="$BASE_DIR/model_download"
REPO_URL='https://github.com/cadritgit/model_download.git'

for cmd in git python3; do
  command -v "$cmd" >/dev/null || { printf '[ERROR] Missing command: %s\n' "$cmd" >&2; exit 1; }
done

if [[ ! -d "$BASE_DIR/ComfyUI" ]]; then
  printf '[ERROR] ComfyUI directory not found: %s/ComfyUI\nUse this script on the runpod-slim ComfyUI template.\n' "$BASE_DIR" >&2
  exit 1
fi

printf '[1/3] Preparing model_download repository...\n'
if [[ -d "$REPO_DIR/.git" ]]; then
  git -C "$REPO_DIR" pull --ff-only
else
  git clone "$REPO_URL" "$REPO_DIR"
fi
cd "$REPO_DIR"

for arg in "$@"; do
  case "$arg" in
    --dry-run|-h|--help)
      python3 minimax_h3_image.py "$@"
      exit 0
      ;;
  esac
done

printf '[2/3] Installing Python download dependencies...\n'
python3 -m pip install -U huggingface_hub hf_xet

printf '[3/3] Downloading official MiniMax H3 Image models...\n'
python3 minimax_h3_image.py "$@"

printf '\n[DONE] MiniMax H3 Image model downloads completed successfully.\n'
