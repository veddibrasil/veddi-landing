#!/usr/bin/env bash
# Publica o site estático na Hostinger por SSH + rsync.
#
#   scripts/deploy.sh         simulação: lista o que mudaria no servidor
#   scripts/deploy.sh --go    publica de verdade
#
# Só os arquivos do site público sobem (HTML, Markdown, llms*.txt, robots, sitemap,
# .htaccess, .well-known/, assets/, modulos/, segmentos/). scripts/, reels/, README,
# zips e afins ficam fora. Em modulos/ e segmentos/ as páginas que saíram do build
# são apagadas no servidor; no resto, nada é apagado.
# Depois de publicar, rode scripts/check_live.sh.
set -euo pipefail
cd "$(dirname "$0")/.."

REMOTE="${VEDDI_REMOTE:-u467964516@185.211.7.226}"
PORT="${VEDDI_PORT:-65002}"
DEST="${VEDDI_DEST:-domains/veddi.com.br/public_html}"

python3 scripts/check_seo.py

DRY=(--dry-run)
if [[ "${1:-}" == "--go" ]]; then
  DRY=()
  if [[ -n "$(git status --porcelain -- . ':!.DS_Store' ':!*.zip')" ]]; then
    echo "aviso: há mudanças não commitadas; elas também vão para o ar." >&2
  fi
fi

RSYNC=(rsync -rltz --itemize-changes -e "ssh -p $PORT" ${DRY[@]+"${DRY[@]}"})
NOISE=(--exclude=.DS_Store --exclude=__MACOSX --exclude='._*')

echo "== raiz"
"${RSYNC[@]}" "${NOISE[@]}" \
  --exclude='/README.md' \
  --include='/*.html' --include='/*.md' \
  --include='/llms.txt' --include='/llms-full.txt' --include='/robots.txt' --include='/sitemap.xml' \
  --include='/.htaccess' --include='/.well-known/***' --include='/assets/***' \
  --include='/mcp/' --include='/mcp/index.php' --include='/mcp/data.json' \
  --include='/????????????????????????????????.txt' \
  --exclude='*' \
  ./ "$REMOTE:$DEST/"

for dir in modulos segmentos; do
  echo "== $dir/ (com remoção de páginas antigas)"
  "${RSYNC[@]}" "${NOISE[@]}" --delete --include='*.html' --include='*.md' --exclude='*' \
    "$dir/" "$REMOTE:$DEST/$dir/"
done

if [[ ${#DRY[@]} -gt 0 ]]; then
  echo "(simulação: nada foi enviado; use --go para publicar)"
fi
