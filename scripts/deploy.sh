#!/bin/bash
# Build and publish web/ to branch main (GitHub Pages). Run from the repo root on branch `source`.
set -e
MSG="${1:?usage: scripts/deploy.sh \"message\"}"
ROOT=$(git rev-parse --show-toplevel); cd "$ROOT"
[ -z "$(git status --porcelain)" ] || { echo "Commit and push your source changes first."; exit 1; }
git fetch -q origin source main
[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/source)" ] || { echo "Local source differs from origin/source: pull/push first."; exit 1; }
python3 build2.py && python3 build_web.py
TMP=$(mktemp -d); trap 'git worktree remove --force "$TMP" 2>/dev/null; rm -rf "$TMP"' EXIT
git worktree add -q "$TMP" origin/main
(cd web && tar cf - .) | (cd "$TMP" && tar xf -)
cd "$TMP" && git add -A
git diff --cached --quiet && { echo "Nothing to deploy."; exit 0; }
git commit -qm "$MSG (source $(git -C "$ROOT" rev-parse --short HEAD))"
git push -q origin HEAD:main && echo "Deployed."
