#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera as páginas de módulos do Veddi.

Uso (na raiz do projeto):
    python3 scripts/build_modulos.py

Saída:
    modulos/index.html          hub com todos os módulos
    modulos/<slug>.html         uma página por módulo
    index.html                  só o trecho entre <!-- MODULES:START --> e <!-- MODULES:END -->
    precos.html                 tabela de preços (seção de planos e simulador copiados da home)
    + tudo que scripts/build_ai.py gera (sitemap, Markdown, llms.txt...), chamado no fim

O conteúdo vive em scripts/modules_data.py (fonte única).
"""
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from modules_data import COMPANY, GROUPS, MODULES, SIGNUP, WHATSAPP  # noqa: E402
from segments_data import (ACTIVATION_FEE, COMBOS, LABELS, NETWORK, NETWORK_SLUG, PLANS, PRICES,  # noqa: E402
                           PRICES_UPDATED, SEGMENTS, TRIAL_DAYS, MODULE_TRIAL_DAYS, combo_total)
import build_ai  # noqa: E402

ICONS = json.loads((Path(__file__).resolve().parent / "icons.json").read_text(encoding="utf-8"))
IMAGES = json.loads((Path(__file__).resolve().parent / "images.json").read_text(encoding="utf-8"))
BASE = "https://veddi.com.br"
OG_IMAGE = BASE + "/assets/images/og-image.png"
LOGO = BASE + "/assets/images/veddi_logo_2.png"

GROUP_OF = {s: g for g in GROUPS for s in g["slugs"]}
TAG_CARD = {"addon": "Add-on", "included": "Incluído no PDV", "soon": "Em breve", "partial": "Keeta em breve"}

ARROW = '<svg width="16" height="16" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M13.5 4.5 21 12m0 0-7.5 7.5M21 12H3"/></svg>'
CHECK = '<svg fill="none" viewBox="0 0 24 24" stroke-width="2.5" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="m4.5 12.75 6 6 9-13.5"/></svg>'
CHEVRON = '<svg width="14" height="14" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="m8.25 4.5 7.5 7.5-7.5 7.5"/></svg>'


def e(text):
    return escape(text, quote=False)


def ea(text):
    return escape(text, quote=True)


def icon(slug, size_cls="module-icon"):
    paths = "\n".join(ICONS[slug])
    return (f'<div class="{size_cls}" aria-hidden="true"><svg fill="none" viewBox="0 0 24 24" '
            f'stroke-width="1.8" stroke="currentColor">{paths}</svg></div>')


def url(slug):
    return f"/modulos/{slug}.html"


# ───────────────────────── cards ─────────────────────────
def card(slug, tag_name="h4"):
    m = MODULES[slug]
    badge = ""
    if m.get("tag"):
        badge = f'<span class="module-badge module-badge--{m["tag"]["kind"]}">{TAG_CARD[m["tag"]["kind"]]}</span>'
    return f'''<a class="module-card fade-in" href="{url(slug)}">
          <div class="module-card__top">
            {icon(slug)}
            {badge}
          </div>
          <{tag_name} class="module-card__title">{e(m["short"])}</{tag_name}>
          <p class="module-card__desc">{e(m["blurb"])}</p>
          <span class="module-card__link">Saiba mais {ARROW}</span>
        </a>'''


def groups_html(card_tag="h4", group_tag="h3"):
    out = []
    for g in GROUPS:
        cards = "\n        ".join(card(s, card_tag) for s in g["slugs"])
        out.append(f'''    <div class="modules-group">
      <div class="modules-group__head">
        <{group_tag} class="modules-group__title">{e(g["title"])}</{group_tag}>
        <p class="modules-group__lead">{e(g["lead"])}</p>
      </div>
      <div class="modules-grid modules-grid--{g["cols"]}">
        {cards}
      </div>
    </div>''')
    return "\n\n".join(out)


def landing_block():
    return f'''<!-- MODULES:START (gerado por scripts/build_modulos.py — não editar à mão) -->
    <div class="modules">
{groups_html()}
    </div>

    <div class="features__more fade-in">
      <a href="/modulos/" class="btn btn-primary">Ver todos os módulos {ARROW}</a>
    </div>
    <!-- MODULES:END -->'''


# ───────────────────────── shared chrome ─────────────────────────
# Links da top bar (ordem do funil: o que é → como começa → quanto custa → dúvidas).
# "Quem Somos" e "Contato" ficam só no rodapé; o contato rápido é o botão flutuante do WhatsApp.
NAV_LINKS = [
    ("como-funciona", "Como funciona"),
    ("planos", "Planos"),
    ("perguntas", "FAQ"),
]
PRICING_PATH = "/precos.html"
CARET = '<svg class="navmenu__caret" width="14" height="14" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="m19.5 8.25-7.5 7.5-7.5-7.5"/></svg>'


def header_html(anchor="/", assets="/", active=False, home=False, rede=False, pricing=False):
    """Top bar. anchor: prefixo das âncoras da landing ("" no index, "/" nas outras páginas).
    assets: prefixo dos arquivos ("" nas páginas da raiz, "/" nas demais)."""
    col_blocks = []
    mob_blocks = []
    for g in GROUPS:
        links = "\n".join(f'              <a href="{url(sl)}">{e(MODULES[sl]["short"])}</a>' for sl in g["slugs"])
        col_blocks.append(
            '            <div class="navmenu__col">\n'
            f'              <p class="navmenu__title">{e(g["title"])}</p>\n{links}\n'
            '            </div>'
        )
        mlinks = "\n".join(f'      <a href="{url(sl)}">{e(MODULES[sl]["short"])}</a>' for sl in g["slugs"])
        mob_blocks.append(f'      <p class="navbar__group-title">{e(g["title"])}</p>\n{mlinks}')
    cols = "\n".join(col_blocks)
    mob_groups = "\n".join(mob_blocks)
    def nav_href(h):
        # Fora da home, "Planos" leva à página de preços (na home, rola até a seção).
        return PRICING_PATH if h == "planos" and anchor else f"{anchor}#{h}"
    plans_cur = ' aria-current="page"' if pricing else ""
    desk = "\n      ".join(f'<a href="{nav_href(h)}"{plans_cur if h == "planos" else ""}>{t}</a>' for h, t in NAV_LINKS)
    mob = "\n    ".join(f'<a href="{nav_href(h)}"{plans_cur if h == "planos" else ""}>{t}</a>' for h, t in NAV_LINKS)
    act = " is-active" if active else ""
    cur = ' aria-current="page"' if home else ""
    opened = " open" if active else ""
    rede_cur = ' aria-current="page"' if rede else ""
    rede_link = f'<a href="{seg_url(NETWORK_SLUG)}"{rede_cur}>Para redes</a>'
    return f"""<header class="navbar">
  <div class="container navbar__inner">
    <a href="/" class="navbar__logo" aria-label="Veddi — Página inicial">
      <img src="{assets}assets/images/veddi_logo_2.png" alt="Veddi" width="4000" height="1433" decoding="async" />
    </a>
    <nav class="navbar__links" aria-label="Navegação principal">
      <a href="/"{cur}>Início</a>
      <div class="navmenu">
        <button class="navmenu__trigger{act}" type="button" aria-expanded="false" aria-controls="navmenu-panel">Módulos {CARET}</button>
        <div class="navmenu__panel" id="navmenu-panel" hidden>
          <div class="navmenu__cols">
{cols}
          </div>
          <a class="navmenu__all" href="/modulos/">Ver todos os módulos {ARROW}</a>
        </div>
      </div>
      {rede_link}
      {desk}
    </nav>
    <div class="navbar__actions">
      <a href="https://app.veddi.com.br/admin/login" class="btn btn-ghost">Entrar</a>
      <a href="{SIGNUP}" class="btn btn-primary">Testar 7 dias grátis</a>
    </div>
    <button class="navbar__hamburger" id="hamburger" aria-label="Abrir menu" aria-expanded="false" aria-controls="mobile-menu">
      <span></span><span></span><span></span>
    </button>
  </div>
  <nav class="navbar__mobile" id="mobile-menu" aria-label="Menu mobile">
    <a href="/"{cur}>Início</a>
    <details class="navbar__group"{opened}>
      <summary>Módulos {CARET}</summary>
{mob_groups}
      <a class="navbar__group-all" href="/modulos/">Ver todos os módulos</a>
    </details>
    {rede_link}
    {mob}
    <a href="https://app.veddi.com.br/admin/login" class="btn btn-ghost">Entrar</a>
    <a href="{SIGNUP}" class="btn btn-primary">Testar 7 dias grátis</a>
  </nav>
</header>"""


SKIP = '<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>\n'


def sync_headers():
    """Mantém a top bar igual no index e nas páginas legais (que têm cópia própria do HTML)."""
    targets = {"index.html": ("", "", True), "termos-de-uso.html": ("/", "", False), "politica-privacidade.html": ("/", "", False),
               "politica-cancelamento.html": ("/", "", False), "politica-entrega.html": ("/", "", False)}
    for name, (anchor, assets, home) in targets.items():
        path = ROOT / name
        html = path.read_text(encoding="utf-8")
        html, n = re.subn(r'<header class="navbar">.*?</header>', lambda _: header_html(anchor, assets, home=home), html, count=1, flags=re.S)
        if n != 1:
            sys.exit(f"top bar não encontrada em {name}")
        if name != "index.html":
            foot = footer_html().replace('src="/assets/', 'src="assets/')
            html, n = re.subn(r'<footer class="footer".*?</footer>', lambda _: foot, html, count=1, flags=re.S)
            if n != 1:
                sys.exit(f"rodapé não encontrado em {name}")
        if "assets/js/nav.js" not in html:
            html = re.sub(r'(<script src="assets/js/main\.js[^"]*"></script>)', r'\1\n<script src="assets/js/nav.js" defer></script>', html, count=1)
        path.write_text(html, encoding="utf-8")


def footer_html():
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(r'<footer class="footer".*?</footer>', index, re.S)
    foot = m.group(0)
    # imagens e âncoras relativas -> absolutas (páginas ficam em /modulos/)
    foot = foot.replace('src="assets/', 'src="/assets/')
    foot = re.sub(r'href="#', 'href="/#', foot)
    foot = re.sub(r'href="((?:termos|politica|sobre|contato)[^"]*\.html)"', r'href="/\1"', foot)
    return foot


def head_html(title, description, path, extra_ld=""):
    canonical = BASE + path
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(title)}</title>
  <meta name="description" content="{ea(description)}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
  <meta name="author" content="Veddi" />
  <meta name="theme-color" content="#7A00A3" />
  <link rel="canonical" href="{canonical}" />

  <meta property="og:type" content="website" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:locale" content="pt_BR" />
  <meta property="og:site_name" content="Veddi" />
  <meta property="og:title" content="{ea(title)}" />
  <meta property="og:description" content="{ea(description)}" />
  <meta property="og:image" content="{OG_IMAGE}" />
  <meta property="og:image:secure_url" content="{OG_IMAGE}" />
  <meta property="og:image:type" content="image/png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Veddi — sistema para restaurantes, delivery e PDV" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:site" content="@veddibrasil" />
  <meta name="twitter:title" content="{ea(title)}" />
  <meta name="twitter:description" content="{ea(description)}" />
  <meta name="twitter:image" content="{OG_IMAGE}" />
  <meta name="twitter:image:alt" content="Veddi — sistema para restaurantes, delivery e PDV" />
{extra_ld}
  <link rel="icon" type="image/png" href="/assets/images/favicon/favicon-96x96.png" sizes="96x96" />
  <link rel="icon" type="image/svg+xml" href="/assets/images/favicon/favicon.svg" />
  <link rel="shortcut icon" href="/assets/images/favicon/favicon.ico" />
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/images/favicon/apple-touch-icon.png" />
  <link rel="manifest" href="/assets/images/favicon/site.webmanifest" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,400;6..12,500;6..12,600;6..12,700&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/assets/css/style.css?v=10" />
</head>'''


def page_ld(title, description, path, items, page_type="WebPage", item_list=None):
    """Dados estruturados compartilhados pelas páginas de módulos."""
    canonical = BASE + path
    breadcrumb_id = canonical + "#breadcrumb"
    graph = [
        {
            "@type": "Organization",
            "@id": BASE + "/#organization",
            "name": "Veddi",
            "legalName": COMPANY["legal_name"],
            "taxID": COMPANY["cnpj"],
            "url": BASE + "/",
            "logo": {"@type": "ImageObject", "url": LOGO},
            "email": COMPANY["email"],
            "telephone": COMPANY["phone"],
            "address": {
                "@type": "PostalAddress",
                "addressLocality": COMPANY["city"],
                "addressRegion": COMPANY["region"],
                "addressCountry": "BR",
            },
        },
        {
            "@type": "WebSite",
            "@id": BASE + "/#website",
            "url": BASE + "/",
            "name": "Veddi",
            "inLanguage": "pt-BR",
            "publisher": {"@id": BASE + "/#organization"},
        },
        {
            "@type": "BreadcrumbList",
            "@id": breadcrumb_id,
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": name, "item": BASE + item_path}
                for i, (name, item_path) in enumerate(items)
            ],
        },
        {
            "@type": page_type,
            "@id": canonical + "#webpage",
            "url": canonical,
            "name": title,
            "description": description,
            "inLanguage": "pt-BR",
            "isPartOf": {"@id": BASE + "/#website"},
            "about": {
                "@type": "SoftwareApplication",
                "@id": BASE + "/#software",
                "name": "Veddi",
                "url": BASE + "/",
                "applicationCategory": "BusinessApplication",
                "operatingSystem": "Web",
            },
            "breadcrumb": {"@id": breadcrumb_id},
            "primaryImageOfPage": {
                "@type": "ImageObject",
                "url": OG_IMAGE,
                "width": 1200,
                "height": 630,
            },
        },
    ]
    if item_list:
        list_id = canonical + "#modules"
        graph[-1]["mainEntity"] = {"@id": list_id}
        graph.append({
            "@type": "ItemList",
            "@id": list_id,
            "numberOfItems": len(item_list),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": MODULES[slug]["title"],
                    "url": BASE + url(slug),
                }
                for i, slug in enumerate(item_list)
            ],
        })
    data = {"@context": "https://schema.org", "@graph": graph}
    return '  <script type="application/ld+json">\n  ' + json.dumps(data, ensure_ascii=False, indent=2).replace("\n", "\n  ") + "\n  </script>"


def breadcrumb_html(items):
    lis = []
    for i, (name, path) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li aria-current="page">{e(name)}</li>')
        else:
            lis.append(f'<li><a href="{path}">{e(name)}</a>{CHEVRON}</li>')
    return '<nav class="breadcrumb" aria-label="Você está em"><ol>' + "".join(lis) + "</ol></nav>"


TAIL = '''
<!-- Botão flutuante WhatsApp -->
<a href="https://wa.me/5544991886565?text=Olá,%20gostaria%20de%20falar%20sobre%20o%20Veddi"
   target="_blank"
   rel="noopener noreferrer"
   class="whatsapp-float"
   aria-label="Falar pelo WhatsApp">
  {wa}
</a>

<script>
  document.getElementById('year').textContent = new Date().getFullYear();
</script>
<script src="/assets/js/main.js?v=8"></script>
<script src="/assets/js/nav.js" defer></script>
<script src="/assets/js/modulos.js" defer></script>
</body>
</html>
'''


def whatsapp_svg():
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(r'<a href="https://wa\.me/5544991886565\?text=[^"]*"\s+target="_blank"\s+rel="noopener noreferrer"\s+class="whatsapp-float".*?(<svg.*?</svg>)', index, re.S)
    return m.group(1)


# ───────────────────────── pages ─────────────────────────
def cta_banner(soon, cta):
    if soon:
        title = 'Quer ser dos <span class="text-orange">primeiros</span> a usar?'
        sub = "Fale com a gente e entre na lista. Enquanto isso, você já pode testar o Veddi por 7 dias."
        btn = f'<a href="{ea(cta["href"])}" target="_blank" rel="noopener" class="btn btn-white">{e(cta["text"])}</a>'
    else:
        title = 'Pronto para colocar seu negócio <span class="text-orange">online?</span>'
        sub = 'Configure sua loja em <span class="text-orange">minutos</span>. Sem contrato, sem complicação.'
        btn = f'<a href="{SIGNUP}" class="btn btn-white">Testar 7 dias grátis</a>'
    return f'''<section class="cta-banner" aria-label="Chamada para ação">
  <div class="cta-banner__inner">
    <h2 class="cta-banner__title">{title}</h2>
    <p class="cta-banner__sub">{sub}</p>
    {btn}
  </div>
</section>'''


def shot_html(s):
    w, h = IMAGES[s["file"]]
    src = f'/assets/images/modulos/{s["file"]}.webp'
    kind = s.get("kind", "wide")
    bar = '<span class="shot__bar" aria-hidden="true"><i></i><i></i><i></i></span>' if kind != "phone" else ""
    return f'''<figure class="shot shot--{kind} fade-in">
        <button class="shot__frame" type="button" data-zoom="{src}" aria-label="Ampliar imagem: {ea(s["title"])}">
          {bar}
          <img src="{src}" alt="{ea(s["alt"])}" width="{w}" height="{h}" loading="lazy" decoding="async" />
          <span class="shot__zoom" aria-hidden="true">Ampliar</span>
        </button>
        <figcaption class="shot__caption">
          <h3 class="shot__title">{e(s["title"])}</h3>
          <p>{e(s["text"])}</p>
        </figcaption>
      </figure>'''


def shots_section(m):
    figs = "\n      ".join(shot_html(s) for s in m["shots"])
    return f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">Na prática</span>
        <h2 class="section-title">Veja como é por dentro</h2>
        <p class="section-subtitle">Telas reais do sistema, com dados fictícios de uma loja de exemplo.</p>
      </div>
      <div class="shots">
      {figs}
      </div>
    </div>'''


def module_cost_note(slug):
    """Quadro "Quanto custa e como testar" dos módulos que têm preço (PLANS). Valores de PRICES."""
    plan = next((p for p in PLANS if p["module"] == slug), None)
    if not plan:
        return ""
    price = brl(PRICES[plan["key"]])
    unit = "por maquininha" if plan["key"] == "maquininha" else "por filial"
    items = [f"<strong>Preço:</strong> {price} por mês {unit}, somado à mesma fatura do plano."]
    if plan["requires"]:
        items.append(f"<strong>Depende de:</strong> {e(plan_name(plan['requires']))} ativo na mesma filial.")
    if plan["key"] == "estoque":
        items.append("<strong>Grátis</strong> na filial que tem PDV e Módulo Fiscal ao mesmo tempo.")
    if plan["key"] == "totem":
        items.append("<strong>Limite:</strong> até 3 totens por filial pelo mesmo preço.")
    if plan["key"] != "maquininha":
        items.append(
            f"<strong>Teste grátis:</strong> {MODULE_TRIAL_DAYS} dias, iniciados em Assinatura, numa filial ativa, uma vez por empresa e por módulo. "
            "Avisamos 3 dias antes do fim e, se você não contratar, o teste expira sem cobrança.")
    lis = "\n".join(f"          <li>{i}</li>" for i in items)
    return f"""
      <aside class="mod-note fade-in">
        <h3 class="mod-note__title">Quanto custa e como testar</h3>
        <ul class="mod-note__list">
{lis}
        </ul>
        <p><a href="/precos.html#montar-plano">Simular o meu plano {ARROW}</a></p>
      </aside>"""


def module_page(slug):
    m = MODULES[slug]
    g = GROUP_OF[slug]
    soon = bool(m.get("tag") and m["tag"]["kind"] == "soon")
    title = f'{m["title"]} — Veddi'
    description = m["lead"]
    path = url(slug)
    crumbs = [("Início", "/"), ("Módulos", "/modulos/"), (m["short"], path)]

    # CTAs do hero
    if m.get("cta"):
        primary = f'<a href="{ea(m["cta"]["href"])}" target="_blank" rel="noopener" class="btn btn-white">{e(m["cta"]["text"])}</a>'
        secondary = f'<a href="{SIGNUP}" class="btn btn-outline-white">Testar 7 dias grátis</a>'
    else:
        primary = f'<a href="{SIGNUP}" class="btn btn-white">{ARROW} Testar 7 dias grátis</a>'
        secondary = '<a href="/precos.html" class="btn btn-outline-white">Ver planos e preços</a>'

    tags = "" if soon else f'<span class="mod-tag">{e(g["title"])}</span>'
    if m.get("tag"):
        tags += f' <span class="mod-tag mod-tag--{m["tag"]["kind"]}">{e(m["tag"]["text"])}</span>'

    hero = f'''<section class="mod-hero">
  <div class="container">
    {breadcrumb_html(crumbs)}
    <div class="mod-hero__body">
      {icon(slug, "mod-hero__icon")}
      <div class="mod-hero__text">
        <div class="mod-hero__tags">{tags}</div>
        <h1 class="mod-hero__title">{e(m["title"])}</h1>
        <p class="mod-hero__lead">{e(m["lead"])}</p>
        <div class="mod-hero__ctas">
          {primary}
          {secondary}
        </div>
      </div>
    </div>
  </div>
</section>'''

    sections = []

    # Veja na prática (telas reais do sistema, com dados fictícios)
    if m.get("shots"):
        sections.append(shots_section(m))

    # Como funciona
    steps = "\n".join(
        f'''        <li class="mod-step fade-in">
          <span class="mod-step__num" aria-hidden="true">{i}</span>
          <h3 class="mod-step__title">{e(t)}</h3>
          <p class="mod-step__desc">{e(d)}</p>
        </li>'''
        for i, (t, d) in enumerate(m["steps"], 1)
    )
    sections.append(f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">{e(m["short"])}</span>
        <h2 class="section-title">{e(m.get("steps_title", "Como funciona"))}</h2>
      </div>
      <ol class="mod-steps mod-steps--{len(m["steps"])}">
{steps}
      </ol>
    </div>''')

    # O que você pode fazer (+ nota)
    feats = "\n".join(f'        <li class="mod-feature fade-in">{CHECK}<span>{e(f)}</span></li>' for f in m["features"])
    note = ""
    if m.get("note"):
        note = f'''
      <aside class="mod-note fade-in">
        <h3 class="mod-note__title">{e(m["note"]["title"])}</h3>
        <p>{e(m["note"]["text"])}</p>
      </aside>'''
    note += module_cost_note(slug)
    sections.append(f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">Recursos</span>
        <h2 class="section-title">O que você pode fazer</h2>
      </div>
      <ul class="mod-features">
{feats}
      </ul>{note}
    </div>''')

    # Extras (Maquininha e Garçom no PDV)
    for x in m.get("extra", []):
        bullets = "\n".join(f'        <li class="mod-feature fade-in">{CHECK}<span>{e(b)}</span></li>' for b in x["bullets"])
        xnote = f'\n      <aside class="mod-note fade-in"><p>{e(x["note"])}</p></aside>' if x.get("note") else ""
        sections.append(f'''<div class="container" id="{x["id"]}">
      <div class="mod-section__head">
        <span class="section-label">{e(x["label"])}</span>
        <h2 class="section-title">{e(x["title"])}</h2>
        <p class="section-subtitle">{e(x["lead"])}</p>
      </div>
      <ul class="mod-features">
{bullets}
      </ul>{xnote}
    </div>''')

    # Veja também
    rel = "\n        ".join(card(s, "h3") for s in m["related"])
    sections.append(segments_strip(m.get("segments", [])) if m.get("segments") else "")
    sections = [x for x in sections if x]
    sections.append(f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">Veja também</span>
        <h2 class="section-title">Funciona junto com</h2>
      </div>
      <div class="modules-grid modules-grid--3">
        {rel}
      </div>
      <p class="mod-all"><a href="/modulos/">Ver todos os módulos {ARROW}</a></p>
    </div>''')

    body_sections = "\n\n".join(
        f'<section class="mod-section{" mod-section--alt" if i % 2 else ""}">\n    {s}\n</section>'
        for i, s in enumerate(sections)
    )

    cta = m.get("cta") or {"text": "", "href": ""}
    return (
        head_html(title, description, path, page_ld(title, description, path, crumbs))
        + "\n<body>\n\n"
        + SKIP + header_html(active=True)
        + '\n\n<main id="conteudo">\n'
        + hero + "\n\n" + body_sections + "\n\n" + cta_banner(soon, cta)
        + "\n</main>\n\n"
        + footer_html()
        + TAIL.format(wa=whatsapp_svg())
    )


def hub_page():
    title = "Módulos para restaurantes e delivery | Veddi"
    description = "Conheça os módulos do Veddi: cardápio digital, pedidos online, pagamentos, PDV, garçom, maquininha, totem, filas de produção, estoque, financeiro e nota fiscal."
    crumbs = [("Início", "/"), ("Módulos", "/modulos/")]
    hero = f'''<section class="mod-hero mod-hero--hub">
  <div class="container">
    {breadcrumb_html(crumbs)}
    <div class="mod-hero__text mod-hero__text--center">
      <div class="mod-hero__tags"><span class="mod-tag">{len(MODULES)} módulos</span></div>
      <h1 class="mod-hero__title">Tudo que o Veddi faz, módulo a módulo</h1>
      <p class="mod-hero__lead">Escolha um módulo para ver como ele funciona na prática, o que está incluído e como se encaixa na sua operação.</p>
      <div class="mod-hero__ctas">
        <a href="{SIGNUP}" class="btn btn-white">{ARROW} Testar 7 dias grátis</a>
        <a href="/precos.html" class="btn btn-outline-white">Ver planos e preços</a>
      </div>
    </div>
  </div>
</section>'''
    body = f'''<section class="mod-section">
  <div class="container">
    <div class="modules">
{groups_html("h3", "h2")}
    </div>
  </div>
</section>'''
    return (
        head_html(
            title,
            description,
            "/modulos/",
            page_ld(
                title,
                description,
                "/modulos/",
                crumbs,
                page_type="CollectionPage",
                item_list=[slug for group in GROUPS for slug in group["slugs"]],
            ),
        )
        + "\n<body>\n\n"
        + SKIP + header_html(active=True)
        + '\n\n<main id="conteudo">\n'
        + hero + "\n\n" + body + "\n\n" + cta_banner(False, {})
        + "\n</main>\n\n"
        + footer_html()
        + TAIL.format(wa=whatsapp_svg())
    )


# ───────────────────────── institucionais ─────────────────────────
def index_section(section_id):
    """Copia uma seção da landing (Quem somos, Fale conosco) para a página própria."""
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(rf'<section class="[^"]*" id="{section_id}".*?</section>', index, re.S)
    if not m:
        sys.exit(f"index.html: seção #{section_id} não encontrada")
    return m.group(0)


def company_section():
    c = COMPANY
    legal = "".join(f'<li><a href="/{f}">{e(t)}</a></li>' for f, t in (
        ("termos-de-uso.html", "Termos de Uso"),
        ("politica-privacidade.html", "Política de Privacidade"),
        ("politica-cancelamento.html", "Cancelamento e Reembolso"),
        ("politica-entrega.html", "Política de Entrega"),
    ))
    return f'''<section class="mod-section mod-section--alt" aria-labelledby="empresa-title">
  <div class="container">
    <div class="mod-section__head">
      <span class="section-label">Empresa</span>
      <h2 class="section-title" id="empresa-title">Dados da empresa</h2>
    </div>
    <div class="company-card">
      <dl class="company-card__data">
        <div><dt>Razão social</dt><dd>{e(c["legal_name"])}</dd></div>
        <div><dt>CNPJ</dt><dd>{e(c["cnpj"])}</dd></div>
        <div><dt>Sede</dt><dd>{e(c["city"])}/{e(c["region"])}, Brasil</dd></div>
        <div><dt>E-mail</dt><dd><a href="mailto:{ea(c["email"])}">{e(c["email"])}</a></dd></div>
        <div><dt>Telefone e WhatsApp</dt><dd><a href="{ea(c["phone_href"])}">{e(c["phone_display"])}</a></dd></div>
      </dl>
      <div class="company-card__legal">
        <p class="company-card__title">Documentos</p>
        <ul>{legal}</ul>
      </div>
    </div>
  </div>
</section>'''


def institutional_page(path, crumb, title, description, h1, lead, section_id, page_type):
    crumbs = [("Início", "/"), (crumb, path)]
    hero = f'''<section class="mod-hero mod-hero--hub">
  <div class="container">
    {breadcrumb_html(crumbs)}
    <div class="mod-hero__text mod-hero__text--center">
      <h1 class="mod-hero__title">{e(h1)}</h1>
      <p class="mod-hero__lead">{e(lead)}</p>
      <div class="mod-hero__ctas">
        <a href="{SIGNUP}" class="btn btn-white">{ARROW} Testar 7 dias grátis</a>
        <a href="{WHATSAPP}" target="_blank" rel="noopener" class="btn btn-outline-white">Falar no WhatsApp</a>
      </div>
    </div>
  </div>
</section>'''
    return (
        head_html(title, description, path, page_ld(title, description, path, crumbs, page_type=page_type))
        + "\n<body>\n\n"
        + SKIP + header_html()
        + '\n\n<main id="conteudo">\n'
        + hero + "\n\n" + index_section(section_id) + "\n\n" + company_section()
        + "\n</main>\n\n"
        + footer_html()
        + TAIL.format(wa=whatsapp_svg())
    )


def about_page():
    return institutional_page(
        "/sobre.html", "Quem somos",
        "Quem somos | Veddi, sistema para restaurantes",
        f"Conheça o Veddi, plataforma brasileira de gestão e vendas para restaurantes e delivery, da {COMPANY['legal_name']} (CNPJ {COMPANY['cnpj']}), de {COMPANY['city']}/{COMPANY['region']}.",
        "Quem somos",
        "O Veddi é uma plataforma brasileira de gestão e vendas para negócios de alimentação, feita para você vender pelo seu próprio canal, sem comissão.",
        "quem-somos", "AboutPage",
    )


def contact_page():
    return institutional_page(
        "/contato.html", "Contato",
        "Contato | Veddi, sistema para restaurantes",
        f"Fale com o Veddi pelo WhatsApp {COMPANY['phone_display']} ou pelo e-mail {COMPANY['email']}. Tire dúvidas sobre o sistema, planos e módulos.",
        "Fale com a gente",
        "Dúvidas sobre o sistema, planos ou módulos? Nossa equipe responde pelo WhatsApp e pelo e-mail.",
        "contato", "ContactPage",
    )


# ───────────────────────── segmentos ─────────────────────────
def seg_url(slug):
    return f"/segmentos/{slug}.html"


def seg_icon(slug, cls="audience__icon"):
    paths = "".join(SEGMENTS[slug]["icon"])
    return (f'<div class="{cls}" aria-hidden="true"><svg fill="none" viewBox="0 0 24 24" '
            f'stroke-width="1.8" stroke="currentColor">{paths}</svg></div>')


def brl(value):
    return f"R${value:,.0f}".replace(",", ".")


def segment_card(slug, tag="h3"):
    sg = SEGMENTS[slug]
    feat = " audience__card--featured" if sg.get("featured") else ""
    return f'''<a class="audience__card{feat} fade-in" href="{seg_url(slug)}">
        {seg_icon(slug)}
        <{tag}>{e(sg["short"])}</{tag}>
        <p>{e(sg["card"])}</p>
        <span class="module-card__link">Ver como funciona {ARROW}</span>
      </a>'''


def segments_block():
    cards = "\n      ".join(segment_card(s) for s in SEGMENTS)
    return f'''<!-- SEGMENTS:START (gerado por scripts/build_modulos.py — não editar à mão) -->
    <div class="audience__grid">
      {cards}
    </div>
    <!-- SEGMENTS:END -->'''


def segments_strip(slugs):
    cards = "\n        ".join(segment_card(s) for s in slugs)
    return f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">Para o seu negócio</span>
        <h2 class="section-title">Quem mais usa</h2>
      </div>
      <div class="audience__grid">
        {cards}
      </div>
    </div>'''


def combo_html(key):
    c = COMBOS[key]
    rows = "\n".join(
        f'            <li><span>{e(LABELS[i])}</span><strong>{brl(PRICES[i])}</strong></li>' for i in c["items"]
    )
    for i in c.get("free", []):
        rows += f'\n            <li class="combo__free"><span>{e(LABELS[i])}</span><strong>Grátis</strong></li>'
    return f'''<div class="combo fade-in">
          <p class="combo__name">{e(c["name"])}</p>
          <p class="combo__total"><sup>R$</sup>{combo_total(key)}<span>/mês</span></p>
          <ul class="combo__items">
{rows}
          </ul>
        </div>'''


def faq_ld(items, canonical):
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": canonical + "#faq",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items
        ],
    }
    return '  <script type="application/ld+json">\n  ' + json.dumps(data, ensure_ascii=False, indent=2).replace("\n", "\n  ") + "\n  </script>"


def faq_html(items):
    return "\n".join(
        f'''        <details class="seg-faq fade-in">
          <summary>{e(q)}</summary>
          <p>{e(a)}</p>
        </details>'''
        for q, a in items
    )


def segment_page(slug):
    sg = SEGMENTS[slug]
    path = seg_url(slug)
    title = sg["title"]
    description = sg["description"]
    crumbs = [("Início", "/"), ("Para quem é", "/#para-quem-e"), (sg["short"], path)]
    ld = page_ld(title, description, path, crumbs) + "\n" + faq_ld(sg["faq"], BASE + path)

    hero = f'''<section class="mod-hero">
  <div class="container">
    {breadcrumb_html(crumbs)}
    <div class="mod-hero__body">
      {seg_icon(slug, "mod-hero__icon")}
      <div class="mod-hero__text">
        <div class="mod-hero__tags"><span class="mod-tag">Para {e(sg["short"].lower())}</span> <span class="mod-tag mod-tag--addon">0% de comissão</span></div>
        <h1 class="mod-hero__title">{e(sg["h1"])}</h1>
        <p class="mod-hero__lead">{e(sg["lead"])}</p>
        <div class="mod-hero__ctas">
          <a href="{SIGNUP}" class="btn btn-white">{ARROW} Testar 7 dias grátis</a>
          <a href="#quanto-custa" class="btn btn-outline-white">Ver quanto custa</a>
        </div>
        <p class="mod-hero__micro">Sem cartão de crédito · Pedidos ilimitados · Cancele quando quiser</p>
      </div>
    </div>
  </div>
</section>'''

    sections = []
    steps = "\n".join(
        f'''        <li class="mod-step fade-in">
          <span class="mod-step__num" aria-hidden="true">{i}</span>
          <h3 class="mod-step__title">{e(t)}</h3>
          <p class="mod-step__desc">{e(d)}</p>
        </li>'''
        for i, (t, d) in enumerate(sg["wins"], 1)
    )
    sections.append(f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">{e(sg["short"])}</span>
        <h2 class="section-title">O que muda na sua operação</h2>
      </div>
      <ol class="mod-steps mod-steps--{len(sg["wins"])}">
{steps}
      </ol>
    </div>''')

    shot = dict(sg["shot"])
    sections.append(f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">Na prática</span>
        <h2 class="section-title">Veja como é por dentro</h2>
        <p class="section-subtitle">Telas reais do sistema, com dados fictícios de uma loja de exemplo.</p>
      </div>
      <div class="shots">
      {shot_html(shot)}
      </div>
    </div>''')

    feats = "\n".join(f'        <li class="mod-feature fade-in">{CHECK}<span>{e(f)}</span></li>' for f in sg["features"])
    sections.append(f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">Recursos</span>
        <h2 class="section-title">O que mais ajuda no dia a dia</h2>
      </div>
      <ul class="mod-features">
{feats}
      </ul>
    </div>''')

    combos = "\n        ".join(combo_html(k) for k in sg["combos"])
    sections.append(f'''<div class="container" id="quanto-custa">
      <div class="mod-section__head">
        <span class="section-label">Quanto custa</span>
        <h2 class="section-title">Preço fixo, sem comissão por pedido</h2>
        <p class="section-subtitle">Exemplos com 1 filial. Cada filial a mais custa {brl(PRICES["branch"])}/mês, e os add-ons são contratados por filial.</p>
      </div>
      <div class="combos combos--{len(sg["combos"])}">
        {combos}
      </div>
      <p class="combos__note">7 dias grátis sem cartão · Taxa de ativação de R$99 cobrada uma vez, na primeira assinatura · Taxas do meio de pagamento à parte · <a href="/precos.html#montar-plano">Montar o meu plano</a></p>
    </div>''')

    rel = "\n        ".join(card(s, "h3") for s in sg["modules"])
    sections.append(f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">Módulos</span>
        <h2 class="section-title">Os módulos que mais combinam</h2>
      </div>
      <div class="modules-grid modules-grid--3">
        {rel}
      </div>
      <p class="mod-all"><a href="/modulos/">Ver todos os módulos {ARROW}</a></p>
    </div>''')

    sections.append(f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">Dúvidas</span>
        <h2 class="section-title">Perguntas de quem tem {e(sg["short"].lower())}</h2>
      </div>
      <div class="seg-faqs">
{faq_html(sg["faq"])}
      </div>
    </div>''')

    others = [s for s in SEGMENTS if s != slug]
    sections.append(segments_strip(others).replace("Quem mais usa", "Outros negócios no Veddi"))

    body_sections = "\n\n".join(
        f'<section class="mod-section{" mod-section--alt" if i % 2 else ""}">\n    {x}\n</section>'
        for i, x in enumerate(sections)
    )
    return (
        head_html(title, description, path, ld)
        + "\n<body>\n\n"
        + SKIP + header_html()
        + '\n\n<main id="conteudo">\n'
        + hero + "\n\n" + body_sections + "\n\n" + cta_banner(False, {})
        + "\n</main>\n\n"
        + footer_html()
        + TAIL.format(wa=whatsapp_svg())
    )


# ───────────────────────── rede de restaurantes ─────────────────────────
def network_price(branches, items):
    """Plano com N filiais + add-ons por filial (Estoque grátis com PDV + Fiscal, como no montador)."""
    return PRICES["base"] + (branches - 1) * PRICES["branch"] + sum(PRICES[i] * branches for i in items)


def numbered_steps(items):
    lis = "\n".join(
        f'''        <li class="mod-step fade-in">
          <span class="mod-step__num" aria-hidden="true">{i}</span>
          <h3 class="mod-step__title">{e(t)}</h3>
          <p class="mod-step__desc">{e(d)}</p>
        </li>'''
        for i, (t, d) in enumerate(items, 1)
    )
    return f'<ol class="mod-steps mod-steps--{len(items)}">\n{lis}\n      </ol>'


def plain_cards(items, cls=""):
    lis = "\n".join(
        f'''        <li class="mod-step mod-step--plain fade-in">
          <h3 class="mod-step__title">{e(t)}</h3>
          <p class="mod-step__desc">{e(d)}</p>
        </li>'''
        for t, d in items
    )
    return f'<ul class="mod-steps mod-steps--{len(items)} {cls}">\n{lis}\n      </ul>'


def head(label, title, sub=""):
    sub_html = f'\n        <p class="section-subtitle">{sub}</p>' if sub else ""
    return f'''<div class="mod-section__head">
        <span class="section-label">{e(label)}</span>
        <h2 class="section-title">{title}</h2>{sub_html}
      </div>'''


def network_matrix(compact=False):
    """Tabela "Na rede / Em cada filial". compact: versão curta para a home."""
    m = NETWORK["matrix"]
    rede = m["rede"][:4] if compact else m["rede"]
    filial = m["filial"][:4] if compact else m["filial"]
    col = lambda items: "\n".join(f'            <li>{CHECK}<span>{e(x)}</span></li>' for x in items)
    return f'''<div class="rede-matrix">
        <div class="rede-matrix__col rede-matrix__col--rede fade-in">
          <p class="rede-matrix__title">Na rede, uma vez só</p>
          <ul>
{col(rede)}
          </ul>
        </div>
        <div class="rede-matrix__col fade-in">
          <p class="rede-matrix__title">Em cada filial, do jeito dela</p>
          <ul>
{col(filial)}
          </ul>
        </div>
      </div>'''


def network_prices():
    rows = []
    for n in NETWORK["price_rows"]:
        rows.append(
            f'''          <tr>
            <td><a href="/precos.html?filiais={n}#montar-plano" data-track="rede-precos">{n} filiais</a></td>
            <td>{brl(network_price(n, []))}</td>
            <td>{brl(network_price(n, ["pdv"]))}</td>
            <td class="comparison__td--veddi">{brl(network_price(n, ["pdv", "fiscal"]))}</td>
          </tr>'''
        )
    body = "\n".join(rows)
    return f'''<div class="comparison__table-wrap rede-table rede-prices">
        <table class="comparison__table">
          <caption class="sr-only">Preço mensal do Veddi por número de filiais</caption>
          <thead>
            <tr>
              <th scope="col">Filiais</th>
              <th scope="col">Plano Veddi</th>
              <th scope="col">+ PDV</th>
              <th scope="col" class="comparison__th--veddi">+ PDV e Fiscal</th>
            </tr>
          </thead>
          <tbody>
{body}
          </tbody>
        </table>
      </div>'''


def network_compare():
    rows = "\n".join(
        f'''          <tr>
            <td>{e(a)}</td>
            <td>{e(b)}</td>
            <td class="comparison__td--veddi">{e(c)}</td>
          </tr>'''
        for a, b, c in NETWORK["compare"]
    )
    return f'''<div class="comparison__table-wrap rede-table">
        <table class="comparison__table">
          <caption class="sr-only">Comparativo entre usar um sistema por loja e usar o Veddi na rede</caption>
          <thead>
            <tr>
              <th scope="col">No dia a dia</th>
              <th scope="col">Um sistema por loja</th>
              <th scope="col" class="comparison__th--veddi">Veddi</th>
            </tr>
          </thead>
          <tbody>
{rows}
          </tbody>
        </table>
      </div>'''


def rede_page():
    slug = NETWORK_SLUG
    sg = SEGMENTS[slug]
    path = seg_url(slug)
    title = sg["title"]
    description = sg["description"]
    crumbs = [("Início", "/"), ("Para quem é", "/#para-quem-e"), (sg["short"], path)]
    ld = page_ld(title, description, path, crumbs) + "\n" + faq_ld(sg["faq"], BASE + path)

    hero = f'''<section class="mod-hero">
  <div class="container">
    {breadcrumb_html(crumbs)}
    <div class="mod-hero__body">
      {seg_icon(slug, "mod-hero__icon")}
      <div class="mod-hero__text">
        <div class="mod-hero__tags"><span class="mod-tag">Para redes e filiais</span> <span class="mod-tag mod-tag--addon">{brl(PRICES["branch"])} por filial a mais</span></div>
        <h1 class="mod-hero__title">{e(sg["h1"])}</h1>
        <p class="mod-hero__lead">{e(sg["lead"])}</p>
        <div class="mod-hero__ctas">
          <a href="{SIGNUP}" class="btn btn-white" data-track="rede-hero">{ARROW} Testar 7 dias grátis</a>
          <a href="#quanto-custa" class="btn btn-outline-white">Calcular para minhas filiais</a>
        </div>
        <p class="mod-hero__micro">Sem cartão de crédito · Sem limite de filiais · Cancele quando quiser</p>
      </div>
    </div>
  </div>
</section>'''

    n5 = network_price(5, [])
    sections = [
        f'''<div class="container">
      {head("O problema", "Mais lojas não deveria significar mais sistemas")}
      {plain_cards(NETWORK["pains"], "rede-pains")}
    </div>''',
        f'''<div class="container">
      {head("Um fluxo só", "O que é da rede fica num lugar. O que é da loja, fica na loja.", "Você configura uma vez o que vale para todas as unidades, e cada filial ajusta só o que é dela.")}
      {network_matrix()}
    </div>''',
        f'''<div class="container">
      {head("Na prática", "Toda a rede numa tela", "Telas reais do sistema, com dados fictícios de uma rede de exemplo com três filiais.")}
      <div class="shots">
      {"".join(shot_html(s) for s in NETWORK["shots"])}
      </div>
    </div>''',
        f'''<div class="container">
      {head("Caminho do pedido", "Do link da marca até o relatório da rede")}
      {numbered_steps(NETWORK["flow"])}
    </div>''',
        f'''<div class="container">
      {head("Quem vê o quê", "Cada um vê a parte que é dele")}
      {plain_cards(NETWORK["roles"])}
      <p class="mod-all"><a href="{url("equipe-permissoes")}">Ver equipe e permissões {ARROW}</a></p>
    </div>''',
        f'''<div class="container">
      {head("Filial nova", "Abrir uma unidade leva minutos, não semanas")}
      {numbered_steps(NETWORK["open_branch"])}
    </div>''',
        f'''<div class="container" id="quanto-custa">
      {head("Quanto custa", "Preço público por filial, sem comissão", f"{brl(PRICES['base'])}/mês com 1 filial e {brl(PRICES['branch'])}/mês a cada filial a mais. PDV ({brl(PRICES['pdv'])}) e Fiscal ({brl(PRICES['fiscal'])}) são por filial, e o Estoque Geral sai grátis com os dois.")}
      {network_prices()}
      <p class="combos__note">Valores por mês · Maquininha, totem e garçom à parte · Taxa de ativação de R$99 cobrada uma vez · 7 dias grátis sem cartão · <a href="/precos.html?filiais=5#montar-plano" data-track="rede-precos">Montar o plano da minha rede</a></p>
    </div>''',
        f'''<div class="container">
      {head("Comparativo", "Um sistema por loja ou uma rede no Veddi")}
      {network_compare()}
    </div>''',
    ]

    rel = "\n        ".join(card(s, "h3") for s in sg["modules"])
    sections.append(f'''<div class="container">
      {head("Módulos", "Os módulos que mais ajudam uma rede")}
      <div class="modules-grid modules-grid--3">
        {rel}
      </div>
      <p class="mod-all"><a href="/modulos/">Ver todos os módulos {ARROW}</a></p>
    </div>''')

    sections.append(f'''<div class="container">
      {head("Dúvidas", "Perguntas de quem tem mais de uma unidade")}
      <div class="seg-faqs">
{faq_html(sg["faq"])}
      </div>
    </div>''')

    others = [s for s in SEGMENTS if s != slug]
    sections.append(segments_strip(others).replace("Quem mais usa", "Para cada tipo de negócio da rede"))

    body_sections = "\n\n".join(
        f'<section class="mod-section{" mod-section--alt" if i % 2 else ""}">\n    {x}\n</section>'
        for i, x in enumerate(sections)
    )
    cta = f'''<section class="cta-banner" aria-label="Chamada para ação">
  <div class="cta-banner__inner">
    <h2 class="cta-banner__title">Coloque a rede toda em <span class="text-orange">uma tela</span></h2>
    <p class="cta-banner__sub">Teste 7 dias grátis com quantas filiais quiser. Com 5 filiais, o plano fica em {brl(n5)} por mês.</p>
    <a href="{SIGNUP}" class="btn btn-white" data-track="rede-cta">Testar 7 dias grátis</a>
  </div>
</section>'''
    return (
        head_html(title, description, path, ld)
        + "\n<body>\n\n"
        + SKIP + header_html(rede=True)
        + '\n\n<main id="conteudo">\n'
        + hero + "\n\n" + body_sections + "\n\n" + cta
        + "\n</main>\n\n"
        + footer_html()
        + TAIL.format(wa=whatsapp_svg())
    )


# ───────────────────────── preços ─────────────────────────
PRICING_COMBOS = ["delivery", "balcao", "completo", "autoatendimento"]


def plan_name(key):
    return next(p["name"] for p in PLANS if p["key"] == key)


def pricing_rows():
    """Linhas da tabela de preços: (item, link, preço, cobrança, observação)."""
    billing = lambda unit: unit.replace("mês", "mensal", 1)
    rows = [("Plano Veddi", None, brl(PRICES["base"]), "mensal",
             "1 filial, pedidos ilimitados, sem comissão por pedido."),
            ("Filial adicional", seg_url(NETWORK_SLUG), brl(PRICES["branch"]), "mensal por filial",
             "Sem limite de filiais. Cardápio da rede, painel unificado.")]
    for p in PLANS[1:]:
        req = f" Requer o {plan_name(p['requires'])} na filial." if p["requires"] else ""
        rows.append((p["name"], url(p["module"]), brl(PRICES[p["key"]]), billing(p["unit"]), p["note"] + req))
    rows += [("Taxa de ativação", None, brl(ACTIVATION_FEE), "uma vez",
              "Cobrada junto com a primeira mensalidade. Não é por filial."),
             ("Teste grátis da conta", None, "R$0", f"{TRIAL_DAYS} dias", "Sem cartão de crédito, com 1 filial e pedidos ilimitados."),
             ("Teste grátis de um módulo", None, "R$0", f"{MODULE_TRIAL_DAYS} dias, uma vez por módulo",
              "Opcional, iniciado em Assinatura, numa filial ativa. Se você não contratar, expira sem cobrança."),
             ("Comissão por pedido", None, "R$0", "nunca", "O Veddi não cobra porcentagem dos seus pedidos.")]
    return rows


def pricing_table():
    body = "\n".join(
        f'''          <tr>
            <td>{f'<a href="{link}">{e(item)}</a>' if link else e(item)}</td>
            <td class="comparison__td--veddi">{price}</td>
            <td>{e(bill)}</td>
            <td class="price-table__note">{e(note)}</td>
          </tr>'''
        for item, link, price, bill, note in pricing_rows()
    )
    return f'''<div class="comparison__table-wrap price-table">
        <table class="comparison__table">
          <caption class="sr-only">Tabela de preços do Veddi, em reais</caption>
          <thead>
            <tr>
              <th scope="col">Item</th>
              <th scope="col" class="comparison__th--veddi">Preço</th>
              <th scope="col">Cobrança</th>
              <th scope="col">O que é</th>
            </tr>
          </thead>
          <tbody>
{body}
          </tbody>
        </table>
      </div>'''


def pricing_faq():
    P, b = PRICES, brl
    addons = ", ".join(p["name"] for p in PLANS[1:-1]) + " e " + PLANS[-1]["name"]
    pdv_fiscal = P["base"] + P["pdv"] + P["fiscal"]
    return [
        ("Quanto custa o Veddi?",
         f"O Plano Veddi custa {b(P['base'])} por mês com 1 filial e pedidos ilimitados, sem comissão por pedido. "
         f"Cada filial a mais custa {b(P['branch'])} por mês, sem limite de filiais. {addons} são add-ons opcionais. "
         f"O teste grátis dura {TRIAL_DAYS} dias e não pede cartão de crédito."),
        ("O Veddi cobra comissão ou taxa por pedido?",
         "Não. O preço é fixo por mês, independente de quantos pedidos você recebe. As taxas do meio de pagamento "
         "(PIX e cartão) são do parceiro de pagamento e ficam à parte, como em qualquer canal de venda."),
        (f"O que é a taxa de ativação de {b(ACTIVATION_FEE)}?",
         "É uma taxa única cobrada junto com a primeira mensalidade, ao assinar depois do teste grátis. Ela cobre a "
         "ativação da conta e a integração de pagamentos. Não se repete e não é cobrada por filial."),
        ("Como funciona o teste grátis?",
         f"São {TRIAL_DAYS} dias desde o cadastro, sem cartão de crédito, com 1 filial e pedidos ilimitados. Os módulos "
         "pagos são liberados depois da assinatura. Se você não assinar até o fim do teste, a loja é suspensa e os dados ficam salvos."),
        ("Posso testar um módulo antes de contratar?",
         f"Sim. Em Assinatura, você pode iniciar {MODULE_TRIAL_DAYS} dias grátis de um módulo elegível numa filial ativa, "
         "uma vez por empresa e por módulo. O Garçom exige o PDV na filial. Avisamos 3 dias antes do fim e, se você não "
         "contratar o módulo, o teste expira sem cobrança. Esse teste é separado dos 7 dias iniciais da conta."),
        ("Os add-ons são cobrados por filial?",
         f"Sim. PDV, Módulo Garçom, Módulo Fiscal, Estoque Geral, Módulo Financeiro e Totem são contratados por filial: "
         f"com 3 filiais usando o PDV, são 3 × {b(P['pdv'])}. A maquininha integrada é cobrada por aparelho, "
         f"{b(P['maquininha'])} por mês cada. Garçom e maquininha exigem o PDV na filial."),
        ("Quanto fica um restaurante com PDV e nota fiscal?",
         f"Com 1 filial: Plano Veddi ({b(P['base'])}) + PDV ({b(P['pdv'])}) + Módulo Fiscal ({b(P['fiscal'])}) = "
         f"{b(pdv_fiscal)} por mês. Nessa filial o Estoque Geral ({b(P['estoque'])}) sai grátis."),
        ("Quanto custa o Veddi para uma rede com 5 filiais?",
         f"O plano com 5 filiais custa {b(network_price(5, []))} por mês ({b(P['base'])} + 4 × {b(P['branch'])}). "
         f"Com o PDV em todas, {b(network_price(5, ['pdv']))}; com PDV e Módulo Fiscal em todas, "
         f"{b(network_price(5, ['pdv', 'fiscal']))}, já com o Estoque Geral grátis."),
        ("Tem fidelidade ou multa para cancelar?",
         "Não. Não existe fidelidade ou contrato de longo prazo. Você cancela quando quiser, direto pelo painel, e a loja "
         "continua no ar até o fim do período já pago."),
        ("Quais custos ficam fora da mensalidade?",
         f"Do Veddi, só a taxa de ativação de {b(ACTIVATION_FEE)}, cobrada uma vez, e os add-ons que você contratar. "
         "Fora do Veddi ficam as taxas do meio de pagamento em PIX e cartão, as taxas da maquininha, cobradas pela "
         "sua credenciadora, e o certificado digital usado para emitir NFC-e, que é contratado com a sua contabilidade "
         "e não passa pelo Veddi."),
    ]


PRICING_INCLUDED = [
    "Pedidos ilimitados, sem comissão",
    "Cardápio digital e link de pedidos com a sua marca",
    "PIX e cartão online, com confirmação automática",
    "Delivery com frete automático, retirada e consumo no local",
    "Cupons, estoque por produto e relatórios",
    "Pedidos do iFood, da 99Food e da Keeta no mesmo painel",
    "Suporte por WhatsApp",
]
PRICING_EXTRA = [
    f"Taxa de ativação de {brl(ACTIVATION_FEE)}, uma vez só",
    "Os add-ons que você escolher, por filial",
    "Taxas do meio de pagamento (PIX e cartão)",
    "Taxas da maquininha, cobradas pela sua credenciadora",
    "Certificado digital para NFC-e, contratado com a sua contabilidade",
]


def pricing_section_from_index():
    """Plano, simulador "Monte o seu plano" e cards de add-on: a mesma seção da home."""
    section = index_section("planos")
    # o link da home para esta página não faz sentido aqui
    return re.sub(r'\s*·\s*<a href="/precos\.html"[^>]*>.*?</a>', "", section, flags=re.S)


def pricing_page():
    path = PRICING_PATH
    P = PRICES
    title = "Preços do Veddi: planos, add-ons e filiais | Veddi"
    description = (f"O Veddi custa {brl(P['base'])}/mês com 1 filial e pedidos ilimitados, sem comissão. Filial extra "
                   f"{brl(P['branch'])}. PDV {brl(P['pdv'])}, Fiscal {brl(P['fiscal'])}, Totem {brl(P['totem'])}. "
                   f"Teste {TRIAL_DAYS} dias grátis.")
    crumbs = [("Início", "/"), ("Preços", path)]
    faq = pricing_faq()
    software = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "@id": BASE + "/#software",
        "name": "Veddi",
        "url": BASE + "/",
        "applicationCategory": "BusinessApplication",
        "operatingSystem": "Web",
        "offers": build_ai.offers_list(),
    }
    ld = (page_ld(title, description, path, crumbs) + "\n" + faq_ld(faq, BASE + path) + "\n"
          + '  <script type="application/ld+json">\n  '
          + json.dumps(software, ensure_ascii=False, indent=2).replace("\n", "\n  ") + "\n  </script>")
    y, m, d = PRICES_UPDATED.split("-")
    updated = f"{d}/{m}/{y}"

    hero = f'''<section class="mod-hero mod-hero--hub">
  <div class="container">
    {breadcrumb_html(crumbs)}
    <div class="mod-hero__text mod-hero__text--center">
      <div class="mod-hero__tags"><span class="mod-tag">Preço público</span> <span class="mod-tag mod-tag--addon">0% de comissão</span></div>
      <h1 class="mod-hero__title">Preços do Veddi</h1>
      <p class="mod-hero__lead">{brl(P["base"])} por mês com 1 filial e pedidos ilimitados, sem comissão por pedido. Cada filial a mais custa {brl(P["branch"])} por mês, e os módulos extras são opcionais, contratados por filial.</p>
      <div class="mod-hero__ctas">
        <a href="{SIGNUP}" class="btn btn-white" data-track="precos-hero">{ARROW} Testar {TRIAL_DAYS} dias grátis</a>
        <a href="#montar-plano" class="btn btn-outline-white">Montar o meu plano</a>
      </div>
      <p class="mod-hero__micro">Sem cartão de crédito · Sem fidelidade · Cancele quando quiser</p>
    </div>
  </div>
</section>'''

    col = lambda items: "\n".join(f'            <li>{CHECK}<span>{e(x)}</span></li>' for x in items)
    combos = "\n        ".join(combo_html(k) for k in PRICING_COMBOS)
    table = f'''<div class="container" id="tabela">
      {head("Tabela de preços", "Todos os preços em uma tabela", "Valores em reais. Os add-ons são opcionais e você liga ou desliga quando quiser.")}
      {pricing_table()}
      <p class="combos__note">Preços conferidos em {updated} · Taxas do meio de pagamento (PIX e cartão) à parte · <a href="/termos-de-uso.html">Termos de uso</a></p>
    </div>'''
    sections = [
        f'''<div class="container">
      {head("O que está no preço", "O que vem no plano e o que fica fora da mensalidade")}
      <div class="rede-matrix">
        <div class="rede-matrix__col rede-matrix__col--rede fade-in">
          <p class="rede-matrix__title">Incluído no Plano Veddi ({brl(P["base"])})</p>
          <ul>
{col(PRICING_INCLUDED)}
          </ul>
        </div>
        <div class="rede-matrix__col fade-in">
          <p class="rede-matrix__title">Fora da mensalidade</p>
          <ul>
{col(PRICING_EXTRA)}
          </ul>
        </div>
      </div>
    </div>''',
        f'''<div class="container" id="exemplos">
      {head("Exemplos", "Quanto fica para cada tipo de operação", f"Exemplos com 1 filial. Cada filial a mais custa {brl(P['branch'])}/mês, e os add-ons são cobrados por filial.")}
      <div class="combos">
        {combos}
      </div>
    </div>''',
        f'''<div class="container" id="filiais">
      {head("Redes", "Quanto custa com mais de uma filial", f"{brl(P['base'])}/mês com 1 filial e {brl(P['branch'])}/mês a cada filial a mais. PDV e Fiscal são por filial, e o Estoque Geral sai grátis com os dois.")}
      {network_prices()}
      <p class="combos__note">Valores por mês · <a href="{seg_url(NETWORK_SLUG)}">Como o Veddi funciona para redes</a></p>
    </div>''',
    ]
    body_sections = "\n\n".join(
        f'<section class="mod-section{" mod-section--alt" if i % 2 else ""}">\n    {x}\n</section>'
        for i, x in enumerate(sections)
    )
    faq_section = f'''<section class="mod-section">
  <div class="container" id="duvidas">
      {head("Dúvidas", "Perguntas sobre preço e cobrança")}
      <div class="seg-faqs">
{faq_html(faq)}
      </div>
  </div>
</section>'''
    return (
        head_html(title, description, path, ld)
        + "\n<body>\n\n"
        + SKIP + header_html(pricing=True)
        + '\n\n<main id="conteudo">\n'
        + hero + "\n\n" + f'<section class="mod-section">\n    {table}\n</section>' + "\n\n"
        + pricing_section_from_index() + "\n\n" + body_sections + "\n\n"
        + index_section("simulador") + "\n\n" + faq_section + "\n\n" + cta_banner(False, {})
        + "\n</main>\n\n"
        + footer_html()
        + TAIL.format(wa=whatsapp_svg())
    )


# ───────────────────────── FAQ da landing ─────────────────────────
def sync_faq_ld(index):
    """Gera o JSON-LD FAQPage a partir do FAQ visível (as duas cópias nunca divergem)."""
    from html import unescape
    items = []
    for m in re.finditer(r'<button class="faq__question"[^>]*>(.*?)</button>\s*<div class="faq__answer">(.*?)</div>', index, re.S):
        q = unescape(re.sub(r"\s+", " ", re.sub(r"<svg.*?</svg>|<[^>]+>", "", m.group(1), flags=re.S)).strip())
        a = unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(2))).strip())
        items.append((q, a))
    if not items:
        sys.exit("FAQ não encontrado em index.html")
    block = "<!-- JSON-LD: FAQPage -->\n" + faq_ld(items, BASE + "/")
    new, n = re.subn(r'<!-- JSON-LD: FAQPage -->\s*<script type="application/ld\+json">.*?</script>', lambda _: block, index, count=1, flags=re.S)
    if n != 1:
        sys.exit("JSON-LD FAQPage não encontrado em index.html")
    return new


def main():
    (ROOT / "modulos").mkdir(exist_ok=True)
    for slug in MODULES:
        (ROOT / "modulos" / f"{slug}.html").write_text(module_page(slug), encoding="utf-8")
    # remove páginas de módulos que saíram do catálogo
    for old in (ROOT / "modulos").glob("*.html"):
        if old.stem != "index" and old.stem not in MODULES:
            old.unlink()
    (ROOT / "modulos" / "index.html").write_text(hub_page(), encoding="utf-8")
    (ROOT / "segmentos").mkdir(exist_ok=True)
    for slug in SEGMENTS:
        page = rede_page() if slug == NETWORK_SLUG else segment_page(slug)
        (ROOT / "segmentos" / f"{slug}.html").write_text(page, encoding="utf-8")
    for old in (ROOT / "segmentos").glob("*.html"):
        if old.stem not in SEGMENTS:
            old.unlink()
    sync_headers()
    (ROOT / "sobre.html").write_text(about_page(), encoding="utf-8")
    (ROOT / "contato.html").write_text(contact_page(), encoding="utf-8")

    index_path = ROOT / "index.html"
    index = index_path.read_text(encoding="utf-8")
    new, n = re.subn(r"<!-- MODULES:START.*?<!-- MODULES:END -->", lambda _: landing_block(), index, flags=re.S)
    if n != 1:
        sys.exit("Marcadores MODULES:START/END não encontrados em index.html")
    new, n = re.subn(r"<!-- SEGMENTS:START.*?<!-- SEGMENTS:END -->", lambda _: segments_block(), new, flags=re.S)
    if n != 1:
        sys.exit("Marcadores SEGMENTS:START/END não encontrados em index.html")
    block = "<!-- NETWORK:START (gerado por scripts/build_modulos.py — não editar à mão) -->\n    " + network_matrix(compact=True) + "\n    <!-- NETWORK:END -->"
    new, n = re.subn(r"<!-- NETWORK:START.*?<!-- NETWORK:END -->", lambda _: block, new, flags=re.S)
    if n != 1:
        sys.exit("Marcadores NETWORK:START/END não encontrados em index.html")
    new = sync_faq_ld(new)
    index_path.write_text(new, encoding="utf-8")
    # depois da home: copia dela a seção de planos, o simulador e o rodapé
    (ROOT / "precos.html").write_text(pricing_page(), encoding="utf-8")
    print(f"ok: {len(MODULES)} módulos + {len(SEGMENTS)} segmentos + hub + preços + landing")
    # sitemap, Markdown, llms.txt e demais arquivos para agentes
    import build_ai
    build_ai.main()


if __name__ == "__main__":
    main()
