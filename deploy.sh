#!/usr/bin/env bash
# One-shot deploy: creates GitHub repo + pushes + enables GitHub Pages.
# Prereq: run `gh auth login` once (browser login). Then: bash deploy.sh
set -euo pipefail
cd "$(dirname "$0")"

gh auth status >/dev/null 2>&1 || { echo "Run 'gh auth login' first."; exit 1; }

USER=$(gh api user -q .login)
REPO=generatorgrove

python3 build.py

# GitHub Pages serves from a branch; we publish the built ./public via docs/ on main
rm -rf docs && cp -R public docs
git add -A
git commit -m "Deploy" >/dev/null 2>&1 || true

if ! gh repo view "$USER/$REPO" >/dev/null 2>&1; then
  gh repo create "$REPO" --public --source . --push
else
  git push -u origin main
fi

# Enable Pages from main /docs
gh api -X POST "repos/$USER/$REPO/pages" \
  -f 'source[branch]=main' -f 'source[path]=/docs' >/dev/null 2>&1 || \
gh api -X PUT "repos/$USER/$REPO/pages" \
  -f 'source[branch]=main' -f 'source[path]=/docs' >/dev/null 2>&1 || true

echo ""
echo "Live in ~1 minute at: https://$USER.github.io/$REPO/"
echo "Custom domain: repo Settings > Pages > Custom domain (after buying one)."
