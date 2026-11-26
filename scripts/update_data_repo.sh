#!/usr/bin/env bash
set -euo pipefail

# Resolve the symlink to the actual data repo (run from the repo root, as pre-commit does)
DATA_DIR=$(readlink -f ./advent-of-code-data-all-years)

# cd into the actual data repo
cd "$DATA_DIR"

git add .
git commit -m "data files" || exit 0  # exit 0 if nothing to commit
git push
