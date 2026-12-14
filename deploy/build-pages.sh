#!/usr/bin/env bash
# Статическая сборка для GitHub Pages: сайт и Storybook в .output/public.
# NUXT_APP_BASE_URL задаёт префикс. Для репозитория salt это /salt/.
# Для сайта вида имя.github.io оставьте /.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# На GitHub Actions Node уже ставит actions/setup-node.
# nvm нужен только локально, если в PATH ещё нет Node 22.
if ! node -v 2>/dev/null | grep -q '^v22\.'; then
  if [[ -s "${NVM_DIR:-$HOME/.nvm}/nvm.sh" ]]; then
    # shellcheck disable=SC1091
    . "${NVM_DIR:-$HOME/.nvm}/nvm.sh"
    nvm use 22 >/dev/null
  fi
fi

echo "Сборка Storybook…"
# Тот же каталог, что у запущенного Storybook, включая концепт, идеи меню и шапку.
export SALT_STORYBOOK_DRAFTS=1
npx storybook build

if [[ -f storybook-static/iframe.html ]]; then
  sed -i 's|src="/vite-inject-mocker-entry.js"|src="./vite-inject-mocker-entry.js"|g' storybook-static/iframe.html
fi

echo "Сборка сайта…"
export NITRO_PRESET=github-pages
export NUXT_APP_BASE_URL="${NUXT_APP_BASE_URL:-/}"
npx nuxt generate

rm -rf .output/public/storybook
cp -a storybook-static .output/public/storybook

echo "Готово: .output/public"
echo "Каталог: ${NUXT_APP_BASE_URL}storybook/"
