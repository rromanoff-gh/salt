#!/usr/bin/env bash
# Собирает сайт и Storybook в release/salt.
#   ./deploy/publish.sh            — только сборка
#   ./deploy/publish.sh --install  — сборка и установка в /var/www/salt
#   SALT_SSH=user@vds ./deploy/publish.sh --upload
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [[ -s "${NVM_DIR:-$HOME/.nvm}/nvm.sh" ]]; then
  # shellcheck disable=SC1091
  . "${NVM_DIR:-$HOME/.nvm}/nvm.sh"
  nvm use 22 >/dev/null
fi

if ! command -v node >/dev/null 2>&1; then
  echo "Нужен Node.js 22 или новее." >&2
  exit 1
fi

mode="build"
case "${1:-}" in
  "") mode="build" ;;
  --install) mode="install" ;;
  --upload) mode="upload" ;;
  *)
    echo "Неизвестный аргумент: $1" >&2
    echo "Использование: ./deploy/publish.sh [--install|--upload]" >&2
    exit 1
    ;;
esac

echo "Сборка сайта…"
npx nuxt build

echo "Сборка Storybook…"
npx storybook build

# Storybook кладёт мокер по абсолютному /vite-inject-mocker-entry.js.
# На подпути /storybook/ нужен относительный адрес.
if [[ -f storybook-static/iframe.html ]]; then
  sed -i 's|src="/vite-inject-mocker-entry.js"|src="./vite-inject-mocker-entry.js"|g' storybook-static/iframe.html
fi

DEST="$ROOT/release/salt"
rm -rf "$DEST"
mkdir -p "$DEST"
cp -a .output "$DEST/output"
cp -a storybook-static "$DEST/storybook"

echo "Готово: $DEST"
echo "Сайт слушает 127.0.0.1:3000, каталог открывается как /storybook/"

install_unit() {
  local target="$1"
  local node_bin run_user
  node_bin="$(command -v node)"
  run_user="$(id -un)"
  if [[ "$node_bin" == /usr/bin/* || "$node_bin" == /usr/local/bin/* ]]; then
    run_user="www-data"
  fi

  sed \
    -e "s|__ROOT__|$target|g" \
    -e "s|__USER__|$run_user|g" \
    -e "s|__NODE__|$node_bin|g" \
    "$ROOT/deploy/systemd/salt.service" > /tmp/salt.service

  sed "s|__ROOT__|$target|g" "$ROOT/deploy/nginx/salt.conf" > /tmp/salt.nginx.conf

  sudo mkdir -p "$target"
  sudo rm -rf "$target/output" "$target/storybook"
  sudo cp -a "$DEST/output" "$target/output"
  sudo cp -a "$DEST/storybook" "$target/storybook"
  sudo chown -R "$run_user:$run_user" "$target"

  sudo cp /tmp/salt.service /etc/systemd/system/salt.service
  sudo cp /tmp/salt.nginx.conf /etc/nginx/sites-available/salt
  sudo ln -sfn /etc/nginx/sites-available/salt /etc/nginx/sites-enabled/salt
  sudo nginx -t
  sudo systemctl daemon-reload
  sudo systemctl enable --now salt.service
  sudo systemctl restart salt.service
  sudo systemctl reload nginx
  echo "Установлено в $target, пользователь процесса: $run_user"
}

if [[ "$mode" == "install" ]]; then
  install_unit "${SALT_PATH:-/var/www/salt}"
fi

if [[ "$mode" == "upload" ]]; then
  if [[ -z "${SALT_SSH:-}" ]]; then
    echo "Для --upload задайте SALT_SSH=user@vds" >&2
    exit 1
  fi
  remote="${SALT_PATH:-/var/www/salt}"
  rsync -az --delete "$DEST/output/" "$SALT_SSH:$remote/output/"
  rsync -az --delete "$DEST/storybook/" "$SALT_SSH:$remote/storybook/"
  rsync -az "$ROOT/deploy/nginx/salt.conf" "$ROOT/deploy/systemd/salt.service" "$SALT_SSH:$remote/deploy/"
  echo "Файлы отправлены на $SALT_SSH:$remote"
  echo "На сервере: sudo systemctl restart salt && sudo systemctl reload nginx"
fi
