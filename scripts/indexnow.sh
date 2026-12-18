#!/usr/bin/env bash
# Avisa Bing, Yandex, Seznam e Naver (protocolo IndexNow) que as URLs do sitemap mudaram.
# Rode depois de scripts/deploy.sh --go. A chave é o arquivo <32 hex>.txt na raiz do site.
#   scripts/indexnow.sh            # todas as URLs do sitemap
#   scripts/indexnow.sh URL [URL]  # só as URLs informadas
set -euo pipefail
cd "$(dirname "$0")/.."
HOST=veddi.com.br
KEYFILE=$(ls | grep -E '^[0-9a-f]{32}\.txt$' | head -1)
[[ -n "$KEYFILE" ]] || { echo "chave IndexNow não encontrada na raiz"; exit 1; }
KEY=${KEYFILE%.txt}

live=$(curl -s "https://$HOST/$KEYFILE")
[[ "$live" == "$KEY" ]] || { echo "https://$HOST/$KEYFILE não está publicado; rode scripts/deploy.sh --go"; exit 1; }

if [[ $# -gt 0 ]]; then urls=("$@"); else
  urls=(); while IFS= read -r u; do urls+=("$u"); done < <(grep -o '<loc>[^<]*</loc>' sitemap.xml | sed 's/<[^>]*>//g')
fi

body=$(python3 -c 'import json,sys; print(json.dumps({"host":sys.argv[1],"key":sys.argv[2],"keyLocation":f"https://{sys.argv[1]}/{sys.argv[2]}.txt","urlList":sys.argv[3:]}))' "$HOST" "$KEY" "${urls[@]}")
code=$(curl -s -o /dev/stderr -w '%{http_code}' -X POST -H 'Content-Type: application/json; charset=utf-8' \
  -d "$body" https://api.indexnow.org/indexnow)
echo "IndexNow: ${#urls[@]} URLs -> HTTP $code (200/202 = aceito)"
[[ "$code" == 200 || "$code" == 202 ]]
