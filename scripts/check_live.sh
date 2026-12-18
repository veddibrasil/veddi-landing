#!/usr/bin/env bash
# Confere em produção a camada para agentes de IA e o bloqueio de arquivos internos.
#   scripts/check_live.sh [https://veddi.com.br]
set -uo pipefail
BASE="${1:-https://veddi.com.br}"
fail=0
ok()  { printf '  ok   %s\n' "$1"; }
bad() { printf '  FALHA %s\n' "$1"; fail=1; }
hdr() { curl -s -o /dev/null -D - "${@:2}" "$BASE$1" | tr -d '\r'; }
code() { curl -s -o /dev/null -w '%{http_code}' "${@:2}" "$BASE$1"; }
expect_code() { local c; c=$(code "$1" "${@:3}"); [[ "$c" == "$2" ]] && ok "$1 -> $c" || bad "$1 -> $c (esperado $2)"; }

echo "Arquivos para agentes"
for p in /robots.txt /sitemap.xml /llms.txt /llms-full.txt /index.md /modulos/index.md /modulos/pdv.md /.well-known/mcp/server-card.json; do
  expect_code "$p" 200
done
curl -s "$BASE/.well-known/mcp/server-card.json" | python3 -m json.tool >/dev/null && ok "server card é JSON válido" || bad "server card inválido"
curl -s "$BASE/robots.txt" | grep -q '^Content-Signal:' && ok "robots.txt com Content-Signal" || bad "robots.txt sem Content-Signal (cache da CDN?)"
[[ $(curl -s "$BASE/sitemap.xml" | grep -c '<lastmod>') -gt 0 ]] && ok "sitemap com lastmod" || bad "sitemap sem lastmod"

echo "Servidor MCP (/mcp)"
mcp() { curl -s -X POST -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -d "$1" "$BASE/mcp"; }
mcp '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"check_live","version":"1"}}}' \
  | grep -q '"serverInfo"' && ok "initialize" || bad "initialize falhou"
mcp '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | grep -q '"get_plans"' && ok "tools/list" || bad "tools/list falhou"
mcp '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_plans","arguments":{}}}' \
  | grep -q '"structuredContent"' && ok "tools/call get_plans" || bad "tools/call get_plans falhou"
c=$(curl -s -o /dev/null -w '%{http_code}' -X POST -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","method":"notifications/initialized"}' "$BASE/mcp")
[[ "$c" == 202 ]] && ok "notificação -> 202" || bad "notificação -> $c (esperado 202)"
expect_code /mcp 405

echo "Negociação de conteúdo"
for p in / /index.html /modulos/ /modulos/pdv.html /segmentos/pizzaria.html /termos-de-uso.html; do
  md=$(hdr "$p" -H 'Accept: text/markdown')
  html=$(hdr "$p" -H 'Accept: text/html')
  grep -qi '^content-type: text/markdown' <<<"$md" && ok "$p com Accept: text/markdown -> markdown" || bad "$p não respondeu markdown"
  grep -qi '^content-type: text/html' <<<"$html" && ok "$p no navegador -> html" || bad "$p não respondeu html"
  grep -Eqi '^vary:.*\baccept[[:space:]]*(,|$)' <<<"$html" && ok "$p com Vary: Accept" || bad "$p sem Vary: Accept"
done
md=$(hdr / -H 'Accept: text/markdown, text/html;q=0.9')
grep -qi '^content-type: text/markdown' <<<"$md" && ok "Markdown preferido -> markdown" || bad "Accept: text/markdown, text/html;q=0.9 não respondeu markdown"
html=$(hdr / -H 'Accept: text/html, text/markdown;q=0.5')
grep -qi '^content-type: text/html' <<<"$html" && ok "HTML preferido -> html" || bad "Accept: text/html, text/markdown;q=0.5 respondeu markdown"
# GPTBot, meta-externalagent, bingbot e afins ficam de fora: o CDN confere o IP desses robôs,
# e o mesmo user-agent vindo daqui leva 403/429 (os robôs de verdade passam).
for ua in ChatGPT-User/1.0 ClaudeBot/1.0 PerplexityBot/1.0; do
  c=$(curl -s -o /dev/null -w '%{http_code}' -A "Mozilla/5.0 (compatible; $ua)" "$BASE/")
  [[ "$c" == 200 ]] && ok "$ua -> 200" || bad "$ua -> $c"
done
hdr / | grep -qi '^link:.*rel="llms.txt"' && ok "Link (RFC 8288) na página inicial" || bad "página inicial sem cabeçalho Link"
home=$(curl -s "$BASE/")
expect_code /favicon.ico 200
expect_code /apple-touch-icon.png 200
grep -q 'navigator.modelContext' <<<"$home" && grep -q 'veddi_get_plans' <<<"$home" && ok "WebMCP registrado no HTML da página inicial" || bad "WebMCP ausente no HTML"
grep -q 'toolname="veddi_simular_comissao"' <<<"$home" && ok "WebMCP declarativo (toolname) no simulador" || bad "simulador sem toolname"
grep -q 'href="/about"' <<<"$home" && grep -q 'href="/contact"' <<<"$home" && grep -q 'href="/terms"' <<<"$home" && ok "links /about, /contact e /terms no rodapé" || bad "rodapé sem links /about, /contact, /terms"
for pair in about:'Quem somos' contact:'Fale com a gente' terms:'Termos de Uso' privacy:'Política de Privacidade'; do
  p=${pair%%:*}; h=${pair#*:}
  body=$(curl -s -w '\n%{http_code}' "$BASE/$p")
  [[ "${body##*$'\n'}" == 200 ]] && grep -q "$h" <<<"$body" && ok "/$p -> 200 ($h)" || bad "/$p não serve a página certa"
done
grep -q 'rel="privacy-policy"' <<<"$home" && grep -q 'rel="terms-of-service"' <<<"$home" && ok "rel=privacy-policy e terms-of-service" || bad "sem rel=privacy-policy/terms-of-service"
grep -q '"telephone": "+55' <<<"$home" && ok "telephone no JSON-LD Organization" || bad "JSON-LD sem telephone"

echo "Comportamento normal preservado"
expect_code / 200
expect_code /modulos/financeiro.html 200
expect_code /sobre.html 200
expect_code /contato.html 200
expect_code /mcp/data.json 200
expect_code /pagina-que-nao-existe-xyz 404
expect_code /pagina-que-nao-existe-xyz.html 404 -H 'Accept: text/markdown'

echo "Arquivos internos bloqueados"
for p in /Arquivo.zip /README.md /nginx.conf /scripts/check_seo.py /reels/package.json; do
  c=$(code "$p" -I)
  [[ "$c" == 403 || "$c" == 404 ]] && ok "$p -> $c" || bad "$p -> $c (deveria ser 403/404)"
done

exit $fail
