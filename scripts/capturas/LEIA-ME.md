# Telas do sistema nas páginas de módulos

As imagens em `assets/images/modulos/` são capturas reais do sistema Veddi com uma empresa
**fictícia** ("Sabor da Casa"). Nenhum dado de cliente real aparece nelas.

Para refazer (por exemplo, quando o painel mudar de visual):

1. No projeto do sistema, crie um banco isolado (`veddi_demo`) no MySQL do Docker e rode as
   migrations nele.
2. Suba uma cópia do app apontando para esse banco, com as chaves externas em branco
   (`demo.env.example`) e o servidor embutido do PHP, não o `artisan serve` (ele ignora as
   variáveis do container e lê o `.env` real).
3. Rode `seed_demo.php` dentro desse container (ele aborta se o banco não for `veddi_demo`).
4. Rode os scripts `capturar*.js` com Playwright (`OUT=<pasta>`), converta para WebP (largura
   máxima de 1280px), atualize `scripts/images.json` e rode `python3 scripts/build_modulos.py`.

Texto e legendas ficam em `scripts/modules_data.py` (campo `shots`).

Para a tela de Integrações (iFood e 99Food), suba a demo com `FOOD99_ENABLED=true` e
`FOOD99_COMPANY_IDS=<id da empresa demo>`; a Keeta fica desligada ("em breve") e `capturar-integracoes.js`
faz o recorte.
