#!/bin/bash
# 导入新文章后一键发布：构建校验 -> commit -> push（Cloudflare Pages 自动部署）
set -e
cd "$(dirname "$0")/.."
HUGO=${HUGO:-$HOME/workspace/tools/bin/hugo}
"$HUGO" --minify
git add -A
git diff --cached --quiet && { echo "无变更"; exit 0; }
git commit -m "${1:-blog: update $(date +%F)}"
git push origin main
echo "已 push，Cloudflare Pages 将自动构建部署 https://blog.bengousol.com"
