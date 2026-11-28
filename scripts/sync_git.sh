#!/usr/bin/env bash
# Read-only by default. Commit and push require explicit environment flags.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p planning
{
  echo "synchronized_at_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "commit_requested=${SYNC_COMMIT:-0}"
  echo "push_requested=${SYNC_PUSH:-0}"
} > planning/last_sync.txt

if ! command -v git >/dev/null 2>&1; then
  echo "git is not installed"
  exit 1
fi
if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "This directory is not a Git repository."
  echo "not_a_repository" >> planning/last_sync.txt
  exit 0
fi

git status --short
git rev-parse --abbrev-ref HEAD || true
git rev-parse HEAD || echo "No commit yet."
git remote -v || true

if [[ "${SYNC_COMMIT:-0}" == "1" ]]; then
  if [[ -z "${SYNC_MESSAGE:-}" ]]; then
    echo "SYNC_COMMIT=1 requires SYNC_MESSAGE."
    exit 2
  fi
  git add -A
  git commit -m "$SYNC_MESSAGE"
fi

if [[ "${SYNC_PUSH:-0}" == "1" ]]; then
  git push
fi

if command -v gh >/dev/null 2>&1; then
  gh auth status || true
fi
