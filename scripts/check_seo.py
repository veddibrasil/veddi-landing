#!/usr/bin/env python3
"""Valida os requisitos básicos de SEO de todas as páginas públicas."""

import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
BASE = "https://veddi.com.br"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_ai  # noqa: E402
from modules_data import MODULES  # noqa: E402
from segments_data import PLANS, PRICES  # noqa: E402


def public_pages():
    return [
        ROOT / "index.html",
        ROOT / "precos.html",
        *sorted((ROOT / "modulos").glob("*.html")),
        *sorted((ROOT / "segmentos").glob("*.html")),
        *sorted(ROOT.glob("politica-*.html")),
        ROOT / "termos-de-uso.html",
        ROOT / "sobre.html",
        ROOT / "contato.html",
    ]


def expected_canonical(path):
    relative = path.relative_to(ROOT).as_posix()
    if relative == "index.html":
        return BASE + "/"
    if relative == "modulos/index.html":
        return BASE + "/modulos/"
    return BASE + "/" + relative


def matches_once(html, pattern, label, path, errors):
    values = re.findall(pattern, html, re.I | re.S)
    if len(values) != 1:
        errors.append(f"{path}: {label} deve aparecer uma vez; encontrado {len(values)}")
    return values[0].strip() if values else ""


def local_target(page, value):
    clean = value.split("#", 1)[0].split("?", 1)[0]
    if not clean:
        return None
    # /about, /contact... são servidos pelo .htaccess a partir da página em português
    clean = {alias: "/" + page_file for page_file, alias in build_ai.ALIASES.items()}.get(clean, clean)
    target = ROOT / clean.lstrip("/") if clean.startswith("/") else page.parent / clean
    return target / "index.html" if clean.endswith("/") else target


def check_ai_readiness(errors, warnings, pages, locations):
    """Camada para agentes de IA (gerada por scripts/build_ai.py) e preços em sincronia."""
    by_loc = {BASE + u: (path, u) for path, u, _ in build_ai.pages()}

    # robots.txt
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    for line in ("User-agent: *", "Allow: /", f"Sitemap: {BASE}/sitemap.xml"):
        if line not in robots:
            errors.append(f"robots.txt: faltando a linha {line!r}")
    if not re.search(r"^Content-Signal: .*search=yes", robots, re.M):
        errors.append("robots.txt: faltando Content-Signal com search=yes")

    # sitemap.xml: lastmod válido em toda URL
    sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    for url in sitemap.findall("s:url", ns):
        loc = url.findtext("s:loc", default="?", namespaces=ns)
        mod = url.findtext("s:lastmod", default="", namespaces=ns)
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", mod) or mod > date.today().isoformat():
            errors.append(f"sitemap.xml: lastmod ausente ou inválido em {loc} ({mod!r})")

    # Markdown de cada página + <link rel="alternate">
    for loc in locations:
        if loc not in by_loc:
            continue
        path, url_path = by_loc[loc]
        md_url = build_ai.md_path(url_path)
        html = path.read_text(encoding="utf-8")
        if f'<link rel="alternate" type="text/markdown" href="{md_url}" />' not in html:
            errors.append(f"{path.relative_to(ROOT)}: sem <link rel=\"alternate\" type=\"text/markdown\">")
        for tag in build_ai.HEAD_LINKS:
            if tag not in html:
                errors.append(f"{path.relative_to(ROOT)}: sem {tag}")
        if build_ai.webmcp_block() not in html:
            errors.append(f"{path.relative_to(ROOT)}: registro WebMCP ausente ou desatualizado (rode scripts/build_modulos.py)")
        md = ROOT / md_url.lstrip("/")
        if not md.exists():
            errors.append(f"{md_url}: versão Markdown não encontrada (rode scripts/build_modulos.py)")
            continue
        text = md.read_text(encoding="utf-8")
        if not text.startswith("# ") or loc not in text:
            errors.append(f"{md_url}: deve começar com '# ' e citar a URL canônica")
        if build_ai.page_markdown(path, url_path) != text:
            errors.append(f"{md_url}: desatualizado em relação ao HTML (rode scripts/build_ai.py)")

    # llms.txt e llms-full.txt
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    if not llms.startswith("# ") or "\n> " not in llms:
        errors.append("llms.txt: deve começar com '# ' seguido de um resumo em '> '")
    linked = set(re.findall(r"\]\((https://veddi\.com\.br/[^)]*)\)", llms))
    for loc in locations:
        if loc not in linked:
            errors.append(f"llms.txt: sem link para {loc}")
    if llms != build_ai.llms_txt():
        errors.append("llms.txt: desatualizado (rode scripts/build_ai.py)")
    panel = ROOT / build_ai.PANEL_MD
    if not panel.exists() or panel.read_text(encoding="utf-8") != build_ai.panel_markdown():
        errors.append("painel.md: ausente ou desatualizado (rode scripts/build_modulos.py)")
    if build_ai.PANEL_URL not in linked:
        errors.append("llms.txt: sem link para painel.md")
    full = ROOT / "llms-full.txt"
    if not full.exists() or full.stat().st_size < 1000:
        errors.append("llms-full.txt: ausente ou vazio")

    # server card + servidor MCP (mcp/index.php lê mcp/data.json)
    try:
        card = json.loads((ROOT / ".well-known/mcp/server-card.json").read_text(encoding="utf-8"))
        info = card.get("serverInfo", {})
        if not (info.get("name") and info.get("version") and "capabilities" in card):
            errors.append("server-card.json: faltando serverInfo.name/version ou capabilities")
        if card.get("transport", {}).get("endpoint") != BASE + "/mcp":
            errors.append(f"server-card.json: transport.endpoint deve ser {BASE}/mcp")
        for res in card.get("resources", []):
            if not (ROOT / res.replace(BASE + "/", "")).exists():
                errors.append(f"server-card.json: recurso inexistente {res}")
        if not (ROOT / "mcp/index.php").exists():
            errors.append("mcp/index.php ausente: o server card aponta para um endpoint sem backend")
        data = json.loads((ROOT / "mcp/data.json").read_text(encoding="utf-8"))
        if data != json.loads(json.dumps(build_ai.mcp_data(), ensure_ascii=False)):
            errors.append("mcp/data.json desatualizado: rode python3 scripts/build_modulos.py")
        if card.get("tools") != [t["name"] for t in data.get("tools", [])]:
            errors.append("server-card.json: lista de tools difere de mcp/data.json")
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"server card ou mcp/data.json: ausente ou inválido ({error})")

    # .htaccess
    htaccess = (ROOT / ".htaccess").read_text(encoding="utf-8")
    for needle, why in (
        ("text/markdown", "negociação de conteúdo para Markdown"),
        ('Header merge Vary "Accept"', "Vary: Accept"),
        ('rel="llms.txt"', "cabeçalho Link (RFC 8288) na página inicial"),
        ("^(scripts|reels", "bloqueio de arquivos que não são do site"),
        ("^mcp/?$ mcp/index.php", "rota /mcp para o servidor MCP"),
    ):
        if needle not in htaccess:
            errors.append(f".htaccess: faltando {why}")

    # WebMCP: registrado só pelo bloco inline do <head> (evita registro duplicado)
    if "modelContext" in (ROOT / "assets/js/main.js").read_text(encoding="utf-8"):
        errors.append("assets/js/main.js: WebMCP deve ficar só no bloco WEBMCP do <head>")
    data_names = {t["name"] for t in json.loads((ROOT / "mcp/data.json").read_text(encoding="utf-8"))["tools"]}
    for t in build_ai.MCP_TOOLS:
        if t["name"] not in data_names:
            errors.append(f"mcp/data.json: ferramenta {t['name']} ausente")

    # Preços: JSON-LD, simulador, cards de add-on e selos dos módulos batem com PRICES
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    ld = next((json.loads(raw) for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', home, re.S)
               if '"SoftwareApplication"' in raw), {})
    offers = {o["name"]: int(o["price"]) for o in ld.get("offers", [])}
    for p in PLANS:
        if offers.get(p["name"]) != PRICES[p["key"]]:
            errors.append(f"index.html: JSON-LD sem a oferta {p['name']} a R${PRICES[p['key']]}")
    for key, price in re.findall(r'name="addon" value="([a-z]+)" data-price="(\d+)"', home):
        if PRICES.get(key) != int(price):
            errors.append(f"index.html: simulador com {key}=R${price}; PRICES diz R${PRICES.get(key)}")
    for slug, price in re.findall(r'<a class="addon-card[^"]*" href="/modulos/([a-z-]+)\.html">.*?<strong>R\$(\d+)</strong>', home, re.S):
        plan = next((p for p in PLANS if p["module"] == slug), None)
        if not plan:
            errors.append(f"index.html: card de add-on /modulos/{slug}.html sem entrada em PLANS")
        elif PRICES[plan["key"]] != int(price):
            errors.append(f"index.html: card {plan['name']} com R${price}; PRICES diz R${PRICES[plan['key']]}")
    for p in PLANS:
        tag = (MODULES.get(p["module"] or "", {}).get("tag") or {}).get("text", "")
        if p["module"] and f"R${PRICES[p['key']]}/" not in tag:
            errors.append(f"modules_data.py: selo de {p['module']} ({tag!r}) não mostra R${PRICES[p['key']]}")

    # Avisos (não bloqueiam): páginas legais que não citam um add-on do catálogo
    terms = re.search(r"<main.*?</main>", (ROOT / "termos-de-uso.html").read_text(encoding="utf-8"), re.S).group(0)
    for p in PLANS[1:]:
        short = p["name"].replace("Módulo ", "")
        if not re.search(rf"\b{re.escape(short)}\b", terms, re.I):
            warnings.append(f"termos-de-uso.html não cita o add-on {p['name']} (R${PRICES[p['key']]})")

    # Página inicial com links para quem somos, contato e páginas legais
    htaccess_text = (ROOT / ".htaccess").read_text(encoding="utf-8")
    for required, alias in build_ai.ALIASES.items():
        if f'href="{alias}"' not in home:
            errors.append(f"index.html: rodapé sem link para {alias}")
        if f"RewriteRule ^{alias[1:]}$ {required} [L]" not in htaccess_text:
            errors.append(f".htaccess: {alias} não serve {required}")
        if f"(https://veddi.com.br/{required})" not in (ROOT / "index.md").read_text(encoding="utf-8"):
            errors.append(f"index.md: sem link para /{required} (agentes leem a versão Markdown)")

    # Ícones na raiz: o renderizador headless dos verificadores pede /favicon.ico; 404 = erro
    for rule, target in (("RewriteRule ^favicon\\.ico$", "assets/images/favicon/favicon.ico"),
                         ("RewriteRule ^apple-touch-icon", "assets/images/favicon/apple-touch-icon.png")):
        if rule not in htaccess_text or not (ROOT / target).is_file():
            errors.append(f".htaccess: {rule} não serve {target}")

    # WebMCP: detecta registerTool em window.toolManager, document.modelContext e navigator.modelContext
    if 'toolname="veddi_simular_comissao"' not in home or "event.agentInvoked" not in (ROOT / "assets/js/main.js").read_text(encoding="utf-8"):
        errors.append("index.html/main.js: simulador sem WebMCP declarativo (toolname + respondWith)")
    for needle in ("window.toolManager", "document.modelContext", "navigator.modelContext"):
        if needle not in home:
            errors.append(f"index.html: bloco WebMCP não testa {needle}")

    # Verificação de Bing e Yandex (o Google Search Console usa registro TXT no DNS)
    for meta, service in (("msvalidate.01", "Bing Webmaster Tools"), ("yandex-verification", "Yandex Webmaster")):
        if f'name="{meta}"' not in home:
            errors.append(f"index.html: sem a meta {meta} ({service} perde a verificação)")


def main():
    errors = []
    titles = {}
    descriptions = {}
    canonicals = []
    pages = public_pages()

    for page in pages:
        html = page.read_text(encoding="utf-8")
        label = page.relative_to(ROOT)
        title = matches_once(html, r"<title>(.*?)</title>", "title", label, errors)
        description = matches_once(
            html, r'<meta name="description" content="(.*?)"', "meta description", label, errors
        )
        canonical = matches_once(
            html, r'<link rel="canonical" href="(.*?)"', "canonical", label, errors
        )
        matches_once(html, r'<meta property="og:title" content="(.*?)"', "og:title", label, errors)
        matches_once(
            html, r'<meta property="og:description" content="(.*?)"', "og:description", label, errors
        )
        matches_once(html, r'<meta property="og:image" content="(.*?)"', "og:image", label, errors)
        matches_once(
            html, r'<meta name="twitter:card" content="(.*?)"', "twitter:card", label, errors
        )

        if len(re.findall(r"<h1\b", html, re.I)) != 1:
            errors.append(f"{label}: deve existir exatamente um h1")
        if not 20 <= len(title) <= 65:
            errors.append(f"{label}: title tem {len(title)} caracteres; esperado entre 20 e 65")
        if not 70 <= len(description) <= 165:
            errors.append(
                f"{label}: meta description tem {len(description)} caracteres; esperado entre 70 e 165"
            )
        if title in titles:
            errors.append(f"{label}: title duplicado com {titles[title]}")
        if description in descriptions:
            errors.append(f"{label}: meta description duplicada com {descriptions[description]}")
        if canonical != expected_canonical(page):
            errors.append(
                f"{label}: canonical incorreta ({canonical!r}); esperado {expected_canonical(page)!r}"
            )
        titles[title] = label
        descriptions[description] = label
        canonicals.append(canonical)

        for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.I | re.S):
            try:
                json.loads(raw)
            except json.JSONDecodeError as error:
                errors.append(f"{label}: JSON-LD inválido ({error})")

        for image in re.findall(r"<img\b[^>]*>", html, re.I):
            if not re.search(r"\balt=", image, re.I):
                errors.append(f"{label}: imagem sem atributo alt")

        for attribute, value in re.findall(r'\b(href|src)="([^"]+)"', html):
            if value.startswith(("http", "//", "#", "mailto:", "tel:", "data:")):
                continue
            target = local_target(page, value)
            if target and not target.exists():
                errors.append(f"{label}: {attribute} local quebrado ({value})")

    sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
    namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locations = [node.text for node in sitemap.findall("s:url/s:loc", namespace)]
    if set(locations) != set(canonicals):
        errors.append("sitemap.xml não contém exatamente as URLs canônicas das páginas públicas")

    json.loads((ROOT / "assets/images/favicon/site.webmanifest").read_text(encoding="utf-8"))

    warnings = []
    check_ai_readiness(errors, warnings, pages, locations)
    for warning in warnings:
        print(f"aviso: {warning}")

    if errors:
        print(f"SEO: {len(errors)} erro(s) em {len(pages)} páginas")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"SEO: ok — {len(pages)} páginas e {len(locations)} URLs validadas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
