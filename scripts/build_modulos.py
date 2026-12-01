#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera as páginas de módulos do Veddi.

Uso (na raiz do projeto):
    python3 scripts/build_modulos.py

Saída:
    modulos/index.html          hub com todos os módulos
    modulos/<slug>.html         uma página por módulo
    sitemap.xml                 sitemap do site
    index.html                  só o trecho entre <!-- MODULES:START --> e <!-- MODULES:END -->

O conteúdo vive em scripts/modules_data.py (fonte única).
"""
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from modules_data import GROUPS, MODULES, SIGNUP, WHATSAPP  # noqa: E402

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
CARET = '<svg class="navmenu__caret" width="14" height="14" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="m19.5 8.25-7.5 7.5-7.5-7.5"/></svg>'


def header_html(anchor="/", assets="/", active=False, home=False):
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
    desk = "\n      ".join(f'<a href="{anchor}#{h}">{t}</a>' for h, t in NAV_LINKS)
    mob = "\n    ".join(f'<a href="{anchor}#{h}">{t}</a>' for h, t in NAV_LINKS)
    act = " is-active" if active else ""
    cur = ' aria-current="page"' if home else ""
    opened = " open" if active else ""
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
      {desk}
    </nav>
    <div class="navbar__actions">
      <a href="https://app.veddi.com.br/admin/login" class="btn btn-ghost">Entrar</a>
      <a href="{SIGNUP}" class="btn btn-primary">Criar conta grátis</a>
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
    {mob}
    <a href="https://app.veddi.com.br/admin/login" class="btn btn-ghost">Entrar</a>
    <a href="{SIGNUP}" class="btn btn-primary">Criar conta grátis</a>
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
    foot = re.sub(r'href="((?:termos|politica)[^"]*\.html)"', r'href="/\1"', foot)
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
  <link rel="stylesheet" href="/assets/css/style.css?v=2" />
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
            "url": BASE + "/",
            "logo": {"@type": "ImageObject", "url": LOGO},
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
<script src="/assets/js/main.js?v=2"></script>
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
        sub = "Fale com a gente e entre na lista. Enquanto isso, você já pode criar sua conta grátis."
        btn = f'<a href="{ea(cta["href"])}" target="_blank" rel="noopener" class="btn btn-white">{e(cta["text"])}</a>'
    else:
        title = 'Pronto para colocar seu negócio <span class="text-orange">online?</span>'
        sub = 'Configure sua loja em <span class="text-orange">minutos</span>. Sem contrato, sem complicação.'
        btn = f'<a href="{SIGNUP}" class="btn btn-white">Criar conta grátis — R$0</a>'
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
        secondary = f'<a href="{SIGNUP}" class="btn btn-outline-white">Criar conta grátis</a>'
    else:
        primary = f'<a href="{SIGNUP}" class="btn btn-white">{ARROW} Criar conta grátis</a>'
        secondary = '<a href="/#planos" class="btn btn-outline-white">Ver planos e preços</a>'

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
    sections.append(f'''<div class="container">
      <div class="mod-section__head">
        <span class="section-label">Recursos</span>
        <h2 class="section-title">O que você pode fazer</h2>
      </div>
      <ul class="mod-features">
{feats}
      </ul>{note}
    </div>''')

    # Extra (Garçom no PDV)
    if m.get("extra"):
        x = m["extra"]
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
    description = "Conheça os módulos do Veddi: cardápio digital, pedidos online, pagamentos, PDV, filas de produção, relatórios, carteira e nota fiscal."
    crumbs = [("Início", "/"), ("Módulos", "/modulos/")]
    hero = f'''<section class="mod-hero mod-hero--hub">
  <div class="container">
    {breadcrumb_html(crumbs)}
    <div class="mod-hero__text mod-hero__text--center">
      <div class="mod-hero__tags"><span class="mod-tag">{len(MODULES)} módulos</span></div>
      <h1 class="mod-hero__title">Tudo que o Veddi faz, módulo a módulo</h1>
      <p class="mod-hero__lead">Escolha um módulo para ver como ele funciona na prática, o que está incluído e como se encaixa na sua operação.</p>
      <div class="mod-hero__ctas">
        <a href="{SIGNUP}" class="btn btn-white">{ARROW} Criar conta grátis</a>
        <a href="/#planos" class="btn btn-outline-white">Ver planos e preços</a>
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


def sitemap():
    urls = [("/", "1.0"), ("/modulos/", "0.9")] + [(url(s), "0.8") for g in GROUPS for s in g["slugs"]]
    urls += [(f"/{p}", "0.3") for p in ("termos-de-uso.html", "politica-privacidade.html", "politica-cancelamento.html", "politica-entrega.html")]
    items = "\n".join(f"  <url><loc>{BASE}{p}</loc><priority>{pr}</priority></url>" for p, pr in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n'


def main():
    (ROOT / "modulos").mkdir(exist_ok=True)
    for slug in MODULES:
        (ROOT / "modulos" / f"{slug}.html").write_text(module_page(slug), encoding="utf-8")
    # remove páginas de módulos que saíram do catálogo
    for old in (ROOT / "modulos").glob("*.html"):
        if old.stem != "index" and old.stem not in MODULES:
            old.unlink()
    (ROOT / "modulos" / "index.html").write_text(hub_page(), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    sync_headers()

    index_path = ROOT / "index.html"
    index = index_path.read_text(encoding="utf-8")
    new, n = re.subn(r"<!-- MODULES:START.*?<!-- MODULES:END -->", lambda _: landing_block(), index, flags=re.S)
    if n != 1:
        sys.exit("Marcadores MODULES:START/END não encontrados em index.html")
    index_path.write_text(new, encoding="utf-8")
    print(f"ok: {len(MODULES)} páginas + hub + sitemap + landing")


if __name__ == "__main__":
    main()
