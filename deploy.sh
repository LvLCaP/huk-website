#!/bin/bash
# Deploys the site to Cloudflare Pages (project hukinteractive) from a clean copy,
# so repo-only files (generate.py, wrangler.toml, notes) are never served.
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
OUT="$(mktemp -d)/huk-deploy"
mkdir -p "$OUT/public"
# Pages Functions are compiled from ./functions next to the published folder,
# so the source is not uploaded as a static file.
cp -R "$SRC/functions" "$OUT/functions"
rsync -a \
  --exclude functions \
  --exclude .git --exclude .wrangler --exclude .DS_Store --exclude __pycache__ \
  --exclude generate.py --exclude wrangler.toml --exclude deploy.sh \
  --exclude .gitignore --exclude "О проекте.md" \
  "$SRC/" "$OUT/public/"
cd "$OUT"
npx wrangler pages deploy public --project-name hukinteractive --branch "${BRANCH:-main}" --commit-dirty=true "$@"
