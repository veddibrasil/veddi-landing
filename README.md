# VEDDI Landing Page

Site público de marketing do VEDDI — HTML/CSS/JS puro, sem dependências de build.

## Estrutura

```
veddi-landing/
  index.html          ← página principal (resumo dos módulos em cards)
  modulos/            ← hub + 1 página por módulo (GERADAS, não editar à mão)
  scripts/            ← geradores (build_modulos.py, build_ai.py), validador e deploy
  sitemap.xml · robots.txt · .htaccess           ← sitemap gerado; .htaccess vai para a Hostinger
  llms.txt · llms-full.txt · **/*.md             ← GERADOS por build_ai.py (versões para agentes de IA)
  .well-known/mcp/server-card.json · mcp/data.json  ← GERADOS por build_ai.py
  mcp/index.php                                  ← servidor MCP público (somente leitura) em /mcp
  <32 hex>.txt                                   ← chave IndexNow (não apagar)
  termos-de-uso.html · politica-*.html  ← páginas legais
  assets/
    css/style.css     ← estilos
    js/main.js        ← interatividade (navbar mobile, FAQ, fade-in)
    images/           ← logos e imagens (copiar do projeto Laravel)
```

## Páginas de módulos

O conteúdo de todos os módulos fica em `scripts/modules_data.py`. Depois de editar:

```bash
python3 scripts/build_modulos.py
```

Isso regenera `modulos/*.html`, `segmentos/*.html`, `precos.html` e o trecho de cards da landing
(entre `<!-- MODULES:START -->` e `<!-- MODULES:END -->` no `index.html`), e no fim roda
`scripts/build_ai.py`.

## Preços e camada para agentes de IA

Preços ficam só em `PRICES` e `PLANS` (`scripts/segments_data.py`). O `build_ai.py` usa esses dados
e o HTML já gerado para produzir:

- `sitemap.xml` com `<lastmod>` = data do último commit de cada página (hoje, se ela tem mudança não commitada);
- uma versão `.md` de cada página pública, a partir do `<main>` do HTML, e o `<link rel="alternate">` para ela;
- `llms.txt`, `llms-full.txt` e `.well-known/mcp/server-card.json`;
- `mcp/data.json`, lido pelo servidor MCP `mcp/index.php` (Streamable HTTP sem sessão em
  `https://veddi.com.br/mcp`, ferramentas `get_plans`, `list_modules`, `get_module`,
  `list_segments`, `get_segment`, `list_screens`, `get_screen`);
- `painel.md`: mapa de todas as telas e funcionalidades do painel, com a disponibilidade de cada uma
  (fonte: `scripts/panel_data.py`; ao liberar ou desligar um recurso no sistema, atualize o status ali);
- as ofertas do JSON-LD `SoftwareApplication` no `index.html` e em `precos.html` (com `UnitPriceSpecification`:
  período de cobrança, taxa de ativação e teste grátis) e os dados da ferramenta WebMCP
  `veddi_get_plans` em `assets/js/main.js` (entre `PLANS:START` e `PLANS:END`).

A página `/precos.html` (tabela, exemplos, redes, FAQ de cobrança) sai de `PRICES`/`PLANS`; a seção de planos
com o simulador e o simulador de comissão são copiados da home. Ao mudar preço, atualize `PRICES_UPDATED`.
O `.htaccess` redireciona `/pricing`, `/precos`, `/planos` e `/prices` para ela.

Textos de preço escritos à mão (cards de add-on, simulador, FAQ, termos) não são gerados:
o `check_seo.py` acusa quando o simulador, os cards, o JSON-LD ou os selos dos módulos
divergem de `PRICES`, e avisa quando os termos de uso não citam um add-on.

O `.htaccess` faz a negociação de conteúdo (`Accept: text/markdown` devolve a versão `.md`
de qualquer página), põe `Vary: Accept`, o cabeçalho `Link` da página inicial e bloqueia
arquivos de trabalho (scripts/, reels/, README, zips).
O rodapé das páginas geradas é copiado do `index.html`: se mudar o rodapé, rode o script de novo
(e ajuste à mão as páginas legais, que têm cópia própria).

Depois de qualquer alteração de conteúdo ou metadados, valide o SEO técnico:

```bash
python3 scripts/check_seo.py
```

O verificador cobre títulos e descrições únicos, URL canônica, Open Graph, Twitter Cards,
um único `h1`, JSON-LD válido, links e imagens locais, manifesto e correspondência com o sitemap.

## Imagens necessárias

Copiar do projeto Laravel (`public/`):

```bash
cp /caminho/para/mistercoxinha/public/logo_roxa.png  assets/images/
cp /caminho/para/mistercoxinha/public/logo_branca.png assets/images/
cp /caminho/para/mistercoxinha/public/favicon/favicon.ico assets/images/
```

## Desenvolvimento local

Abrir direto no browser ou usar um servidor estático:

```bash
# Python (mais simples)
python3 -m http.server 3000

# Node.js (npx)
npx serve .

# VS Code: instale a extensão "Live Server" e clique em "Go Live"
```

Acesse: http://localhost:3000

## Deploy (Hostinger)

O site roda na Hostinger (LiteSpeed, CDN hcdn) em `domains/veddi.com.br/public_html`, com acesso
SSH por chave (porta 65002; dados em hPanel → Avançado → Acesso SSH).

```bash
python3 scripts/build_modulos.py   # se mudou conteúdo
scripts/deploy.sh                  # simulação: lista o que vai mudar
scripts/deploy.sh --go             # publica (roda o check_seo.py antes)
scripts/check_live.sh              # confere produção: Markdown, headers, MCP, 404, bloqueios
scripts/indexnow.sh                # avisa Bing/Yandex (IndexNow) das URLs do sitemap
```

O deploy sobe só os arquivos do site público. Não edite arquivos direto no gerenciador de
arquivos da Hostinger: o próximo deploy sobrescreve, e o repositório fica sem a mudança.

## Personalização

- **URL do app**: Substituir `https://app.veddi.com.br/cadastro` pelo domínio real do app Laravel
- **Logos**: Adicionar `assets/images/logo_roxa.png` e `assets/images/logo_branca.png`
- **Preços**: editar `PRICES`/`PLANS` em `scripts/segments_data.py`, rodar o build e ajustar os textos à mão que o `check_seo.py` apontar
- **Open Graph image**: Adicionar `assets/images/og-image.png` (1200×630px)

## Google Analytics 4

O site possui integração com Google Analytics 4 e consentimento opt-in. Nenhuma
tag ou dado de analytics é enviado antes da autorização do visitante.

O ID de medição `G-C48NBDSG6E`, associado ao contêiner `GTM-TS29GMG5`, está
configurado em `assets/js/main.js`. Após publicar, abra o site, aceite os cookies
de analytics e confira a visita no relatório **Tempo real** da propriedade GA4.

São medidos visualizações de página e os eventos `signup_click`, `login_click`,
`whatsapp_click`, `email_click` e `module_click`. URLs são enviadas sem query
strings para reduzir o risco de coleta acidental de dados pessoais. A coleta só
é ativada em `veddi.com.br` e `www.veddi.com.br`.
