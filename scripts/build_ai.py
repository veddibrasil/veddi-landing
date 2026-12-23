#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera a camada do site para buscadores e agentes de IA.

Uso (na raiz do projeto; o build_modulos.py já chama este script no fim):
    python3 scripts/build_ai.py

Saída:
    sitemap.xml                         URLs canônicas com <lastmod> real (git)
    <página>.md                         versão Markdown de cada página pública
    llms.txt                            resumo do site para LLMs (llmstxt.org)
    llms-full.txt                       todas as páginas em Markdown, num arquivo só
    .well-known/mcp/server-card.json    server card do servidor MCP (mcp/index.php)
    mcp/data.json                       dados do servidor MCP
    index.html                          ofertas do JSON-LD (SoftwareApplication) a partir de PLANS
    + no <head> de cada página: <link rel="alternate" type="text/markdown">, rel="privacy-policy",
      rel="terms-of-service" e o registro WebMCP (entre WEBMCP:START/END), com as mesmas
      ferramentas do servidor MCP, lendo /mcp/data.json

Fontes: scripts/modules_data.py e scripts/segments_data.py (PRICES, PLANS).
"""
import json
import re
import subprocess
import sys
from datetime import date
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from modules_data import COMPANY, GROUPS, MODULES, SIGNUP, WHATSAPP  # noqa: E402
from segments_data import ACTIVATION_FEE, MODULE_TRIAL_DAYS, PLANS, PRICES, SEGMENTS, TRIAL_DAYS  # noqa: E402
from panel_data import APP as PANEL_APP, AREAS as PANEL_AREAS, STATUS as PANEL_STATUS, all_screens  # noqa: E402

BASE = "https://veddi.com.br"
PRICING_URL = BASE + "/precos.html"
EMAIL = COMPANY["email"]
CNPJ = COMPANY["cnpj"]
LOGIN = "https://app.veddi.com.br/admin/login"
INSTITUTIONAL = [
    ("sobre.html", "Quem somos"),
    ("contato.html", "Contato"),
]
# Caminhos em inglês usados no rodapé: verificadores de agentes procuram about/contact/terms
# no endereço do link. O .htaccess serve cada um com 200 a partir da página em português,
# cujo <link rel="canonical"> continua apontando para a URL em português.
ALIASES = {
    "sobre.html": "/about",
    "contato.html": "/contact",
    "termos-de-uso.html": "/terms",
    "politica-privacidade.html": "/privacy",
}
LEGAL = [
    ("termos-de-uso.html", "Termos de Uso"),
    ("politica-privacidade.html", "Política de Privacidade"),
    ("politica-cancelamento.html", "Cancelamento e Reembolso"),
    ("politica-entrega.html", "Política de Entrega"),
]
SUMMARY = (
    "Sistema para restaurantes, lanchonetes e delivery: cardápio digital, pedidos pelo próprio link "
    "sem comissão, PIX confirmado automaticamente, PDV com mesas e comandas, totem de autoatendimento, "
    "nota fiscal (NFC-e), estoque e gestão financeira. "
    f"Plano fixo de R${PRICES['base']}/mês com 1 filial e pedidos ilimitados, "
    f"R${PRICES['branch']}/mês por filial a mais; {TRIAL_DAYS} dias de teste grátis, sem cartão de crédito. "
    "Funciona no navegador, sem instalar nada."
)


# ───────────────────────── páginas ─────────────────────────
def pages():
    """Páginas públicas na ordem do sitemap: (arquivo, caminho da URL, prioridade)."""
    items = [(ROOT / "index.html", "/", "1.0"), (ROOT / "precos.html", "/precos.html", "0.9"),
             (ROOT / "modulos" / "index.html", "/modulos/", "0.9")]
    items += [(ROOT / "modulos" / f"{s}.html", f"/modulos/{s}.html", "0.8") for g in GROUPS for s in g["slugs"]]
    items += [(ROOT / "segmentos" / f"{s}.html", f"/segmentos/{s}.html", "0.8") for s in SEGMENTS]
    items += [(ROOT / f, f"/{f}", "0.5") for f, _ in INSTITUTIONAL]
    items += [(ROOT / f, f"/{f}", "0.3") for f, _ in LEGAL]
    return items


def md_path(url_path):
    """/ -> /index.md · /modulos/ -> /modulos/index.md · /x/y.html -> /x/y.md"""
    if url_path.endswith("/"):
        return url_path + "index.md"
    return url_path[: -len(".html")] + ".md"


def lastmod(path):
    """Data do último commit do arquivo; hoje, se ele tem mudança ainda não commitada."""
    rel = path.relative_to(ROOT).as_posix()
    run = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if not run("status", "--porcelain", "--", rel):
        committed = run("log", "-1", "--format=%cs", "--", rel)
        if committed:
            return committed
    return date.today().isoformat()


# ───────────────────────── HTML -> Markdown ─────────────────────────
SKIP_TAGS = {"script", "style", "svg", "noscript", "template", "form", "select", "textarea",
             "iframe", "canvas", "video", "audio", "img", "picture", "nav", "input", "output"}
BLOCK_TAGS = {"p", "div", "section", "article", "header", "footer", "aside", "figure", "figcaption",
              "blockquote", "dl", "dt", "dd", "details", "summary", "main", "address", "caption"}
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class MarkdownConverter(HTMLParser):
    """Conversor simples e previsível do <main> das páginas para Markdown.

    Um <a> que envolve blocos (card com título e texto) vira link no primeiro título
    de dentro dele; o rótulo do card ("Saiba mais", classe *__link) é descartado.
    """

    OPEN, CLOSE = "\x01", "\x02"   # marcadores de **negrito**, resolvidos no fim

    def __init__(self, page_url):
        super().__init__(convert_charrefs=True)
        self.page_url = page_url
        self.blocks = []
        self.inline = [[]]      # pilha de buffers inline (a, strong, em)
        self.links = []         # <a> abertos: {"href", "block", "used"}
        self.skip_stack = []    # tags que abriram um trecho ignorado
        self.lists = []         # pilha de ["ul"|"ol", contador]
        self.heading = None
        self.table = None
        self.row = None
        self.in_main = False

    # helpers
    def text(self):
        return re.sub(r"\s+", " ", "".join("".join(b) for b in self.inline)).strip()

    def collapse(self):
        """Um bloco começou dentro de <a>/<strong>: o link passa a ser de bloco."""
        if len(self.inline) > 1:
            self.inline = [[x for b in self.inline for x in b]]
        for link in self.links:
            link["block"] = True

    def flush(self, prefix=""):
        content = self.text()
        self.inline = [[]]
        if content:
            self.blocks.append(prefix + content)

    def block_start(self, prefix=""):
        self.collapse()
        self.flush(prefix)

    def skips(self, tag, a):
        cls = a.get("class") or ""
        return (
            tag in SKIP_TAGS
            or a.get("aria-hidden") == "true"
            or "hidden" in a
            or "data-md-skip" in a
            or "skip-link" in cls
            or (any(l["block"] for l in self.links) and re.search(r"__link\b", cls))
        )

    def cont(self):
        return ("  " * len(self.lists)) if self.lists else ""

    # parser
    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.in_main = True
            return
        if not self.in_main or tag in VOID_TAGS and tag != "br":
            return
        if self.skip_stack:
            self.skip_stack.append(tag)
            return
        a = dict(attrs)
        if self.skips(tag, a):
            self.skip_stack = [tag]
            return
        if re.fullmatch(r"h[1-6]", tag):
            self.block_start(self.cont())
            self.heading = int(tag[1])
        elif tag in ("ul", "ol"):
            self.block_start(self.cont())
            self.lists.append([tag, 0])
        elif tag == "li":
            self.block_start(self.cont())
            if self.lists:
                kind, n = self.lists[-1]
                self.lists[-1][1] += 1
                self.inline[0].append(f"\x03{'  ' * (len(self.lists) - 1)}{f'{n + 1}.' if kind == 'ol' else '-'} ")
        elif tag == "table":
            self.block_start()
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.inline = [[]]
        elif tag == "button":
            self.block_start(self.cont())
            if "faq__question" in (a.get("class") or ""):
                self.heading = 3
        elif tag == "a":
            self.inline.append([])
            self.links.append({"href": a.get("href") or "", "block": False, "used": False, "start": len(self.blocks)})
        elif tag in ("strong", "b", "em", "i"):
            self.inline.append([])
        elif tag == "br":
            self.inline[-1].append(" ")
        elif tag in BLOCK_TAGS:
            self.block_start(self.cont())

    def handle_endtag(self, tag):
        if tag == "main":
            self.flush()
            self.in_main = False
            return
        if not self.in_main or tag in VOID_TAGS:
            return
        if self.skip_stack:
            self.skip_stack.pop()
            return
        if re.fullmatch(r"h[1-6]", tag) or (tag == "button" and self.heading):
            level = self.heading or 3
            self.heading = None
            content = self.text()
            labels = []
            for link in self.links:
                if link["block"] and not link["used"] and content:
                    content = self.render_link(content, link["href"])
                    link["used"] = True
                    # selos do card ("Add-on", "Em breve") vêm antes do título no HTML
                    labels = self.blocks[link["start"]:]
                    del self.blocks[link["start"]:]
                    break
            self.inline = [[]]
            if content:
                self.blocks.append(self.cont() + "#" * level + " " + content)
            self.blocks += [self.cont() + f"*{x.strip()}*" for x in labels if not x.lstrip().startswith(("#", "\x03"))]
        elif tag in ("ul", "ol"):
            self.block_start(self.cont())
            if self.lists:
                self.lists.pop()
        elif tag in ("li", "button") or tag in BLOCK_TAGS:
            self.block_start(self.cont())
        elif tag in ("td", "th") and self.row is not None:
            self.row.append(self.text().replace("|", "\\|"))
            self.inline = [[]]
        elif tag == "tr" and self.table is not None and self.row is not None:
            if any(self.row):
                self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            if self.table:
                self.blocks.append(self.render_table(self.table))
            self.table = None
        elif tag == "a" and self.links:
            link = self.links.pop()
            if link["block"]:
                if not link["used"]:
                    content = self.text()
                    self.inline = [[]]
                    if content:
                        self.blocks.append(self.cont() + self.render_link(content, link["href"]))
                else:
                    self.flush(self.cont())
            elif len(self.inline) > 1:
                content = "".join(self.inline.pop())
                self.inline[-1].append(self.render_link(content, link["href"]))
        elif tag in ("strong", "b") and len(self.inline) > 1:
            content = "".join(self.inline.pop()).strip()
            self.inline[-1].append(f"{self.OPEN}{content}{self.CLOSE}" if content else "")
        elif tag in ("em", "i") and len(self.inline) > 1:
            content = "".join(self.inline.pop()).strip()
            self.inline[-1].append(f"*{content}*" if content else "")

    def handle_data(self, data):
        if self.in_main and not self.skip_stack:
            self.inline[-1].append(data)

    def render_link(self, content, href):
        content = re.sub(r"\s+", " ", content).strip()
        if not content:
            return ""
        if not href or href == "#" or href.startswith("javascript:"):
            return content
        return f"[{content}]({urljoin(self.page_url, href)})"

    @staticmethod
    def render_table(rows):
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
        lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return "\n".join(lines)


def tidy(block):
    o, c = MarkdownConverter.OPEN, MarkdownConverter.CLOSE
    block = re.sub(rf"(?<=[\w%)]){o}", " " + o, block)
    block = re.sub(rf"{c}(?=[\w(])", c + " ", block)
    block = block.replace(o, "**").replace(c, "**")
    return re.sub(r" ([.,;:!?)])", r"\1", block)


def html_to_markdown(html, page_url):
    parser = MarkdownConverter(page_url)
    parser.feed(html)
    parser.close()
    out = []
    for block in parser.blocks:
        block = tidy(block)
        item = block.lstrip().startswith("\x03")
        block = block.replace("\x03", "").rstrip()
        if item:
            block = block.lstrip()
            if block.endswith(("- ", "-")) or re.fullmatch(r"\s*(-|\d+\.)", block):
                continue
        # itens de lista seguidos ficam juntos; continuação de item vai para a mesma linha
        prev_item = out and re.match(r"\s*(-|\d+\.) ", out[-1].splitlines()[-1])
        if item and prev_item:
            out[-1] += "\n" + block
        elif prev_item and block.startswith("  ") and not block.lstrip().startswith("#"):
            out[-1] += " " + block.strip()
        else:
            out.append(block if block.startswith("|") else block.strip())
    return "\n\n".join(out)


def page_markdown(path, url_path):
    html = path.read_text(encoding="utf-8")
    canonical = BASE + url_path
    title = unescape(re.search(r"<title>(.*?)</title>", html, re.S).group(1).strip())
    desc = unescape(re.search(r'<meta name="description" content="(.*?)"', html, re.S).group(1).strip())
    blocks = html_to_markdown(html, canonical).split("\n\n")
    h1 = next((i for i, b in enumerate(blocks) if b.startswith("# ")), None)
    first = blocks.pop(h1) if h1 is not None else f"# {title}"
    body = "\n\n".join(blocks)
    quote = "" if desc in body else f"> {desc}\n\n"
    links = lambda items: " · ".join(f"[{label}]({BASE}/{f})" for f, label in items)
    return (f"{first}\n\n{quote}{body}\n\n---\n\n"
            f"Empresa: {links(INSTITUTIONAL)}\n\n"
            f"Legal: {links(LEGAL)}\n\n"
            f"Fonte: {canonical} · VEDDI TECH LTDA, CNPJ {CNPJ}\n")


# ───────────────────────── arquivos gerados ─────────────────────────
def sitemap():
    rows = []
    for path, url_path, priority in pages():
        rows.append(f"  <url><loc>{BASE}{url_path}</loc><lastmod>{lastmod(path)}</lastmod><priority>{priority}</priority></url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n")


def brl(value):
    return f"R${value}"


def plan_line(p):
    price = brl(PRICES[p["key"]])
    req = f", requer {next(x['name'] for x in PLANS if x['key'] == p['requires'])}" if p["requires"] else ""
    return f"{p['name']}: {price}/{p['unit']}{req}. {p['note']}"


def plans_markdown():
    lines = [f"- {plan_line(p)}" for p in PLANS]
    lines.append(f"- Taxa única de ativação de {brl(ACTIVATION_FEE)}, cobrada junto com a primeira mensalidade.")
    lines.append(f"- Teste grátis de {TRIAL_DAYS} dias, sem cartão de crédito. Sem fidelidade; cancele quando quiser.")
    lines.append("- Taxas do meio de pagamento (PIX e cartão) são à parte.")
    return "\n".join(lines)


PANEL_MD = "painel.md"
PANEL_URL = BASE + "/" + PANEL_MD


def panel_screens():
    """Telas do painel em lista plana (para o MCP e o WebMCP), com área, endereço completo e links."""
    out = []
    for area, sc in all_screens():
        plan = next((p for p in PLANS if p["module"] == sc["module"]), None) if sc["module"] else None
        out.append({
            "slug": sc["slug"],
            "name": sc["name"],
            "area": area["title"],
            "where": sc["where"],
            "address": (PANEL_APP + sc["path"]) if sc["path"] else None,
            "summary": sc["summary"],
            "items": sc["items"],
            "status": sc["status"],
            "availability": PANEL_STATUS[sc["status"]],
            "requires": sc["requires"],
            "new": sc["new"],
            "module_page": f"{BASE}/modulos/{sc['module']}.html" if sc["module"] else None,
            "module_price": ({"value": PRICES[plan["key"]], "currency": "BRL", "period": plan["unit"]} if plan else None),
        })
    return out


def panel_markdown():
    """painel.md: mapa de todas as telas e funcionalidades do painel, com a disponibilidade de cada uma."""
    screens = panel_screens()
    out = [
        "# Veddi: mapa do painel, telas e funcionalidades",
        "",
        f"> Todas as telas do painel do Veddi e das páginas públicas do cliente, com onde encontrar cada uma, o que faz e se está disponível. "
        f"Painel e apps ficam em {PANEL_APP}; o site institucional é {BASE}/. Valores de planos em [Preços]({PRICING_URL}).",
        "",
        "## Como ler a disponibilidade",
        "",
    ]
    out += [
        "- **Disponível** (`disponivel`): funciona em toda conta; algumas telas pedem configuração na filial.",
        "- **Módulo contratado** (`addon`): funciona com o módulo pago ativo (preço na página do módulo; teste grátis de "
        f"{MODULE_TRIAL_DAYS} dias).",
        "- **Em liberação gradual** (`gradual`): vem desligado por padrão; só funciona depois que o Veddi habilita para a empresa "
        "(fale com o suporte). Não trate como disponível a todos.",
    ]
    out += [
        "- **Novo** marca o que entrou nas últimas versões do painel.",
        "- Telas internas da equipe Veddi não aparecem aqui.",
        "",
        "## Novidades por disponibilidade",
        "",
    ]
    for status, title in (("disponivel", "Novas e disponíveis"), ("addon", "Novas, com módulo contratado"),
                          ("gradual", "Novas, em liberação gradual (desligadas por padrão)")):
        names = [f"[{s['name']}](#{s['slug']})" for s in screens if s["new"] and s["status"] == status]
        if names:
            out.append(f"- **{title}:** " + "; ".join(names))
    out += ["", "## Regras que valem para o painel", "",
            "- O Veddi não cobra comissão por pedido. Pagamentos online (PIX e cartão) têm tarifas próprias do meio de pagamento.",
            "- Clientes do CRM são só os dos canais próprios (link, PDV e totem). Clientes de iFood, 99Food e Keeta não entram.",
            "- E-mail de campanha só vai a quem autorizou. Não há cashback, programa de fidelidade nem campanha por WhatsApp.",
            "- Preços por canal e Happy Hour valem só nos canais próprios; preços de marketplace não são alterados.",
            "- A Veddi IA lê dados e responde; não altera nada e não recebe dados pessoais de consumidores.",
            "- Pedir pelo WhatsApp conversando com o cliente ainda está em desenvolvimento; a API de pedidos para um atendimento externo é liberada por empresa.",
            f"- Módulos pagos têm teste grátis de {MODULE_TRIAL_DAYS} dias (uma vez por módulo e empresa). Conta nova: {TRIAL_DAYS} dias grátis sem cartão.",
            ""]
    for area in PANEL_AREAS:
        out += [f"## {area['title']}", "", area["lead"], ""]
        for sc in (s for s in screens if s["area"] == area["title"]):
            badges = [{"disponivel": "Disponível", "addon": "Módulo contratado", "gradual": "Em liberação gradual"}[sc["status"]]] + (["Novo"] if sc["new"] else [])
            out += [f'<a id="{sc["slug"]}"></a>', f"### {sc['name']}", "", sc["summary"], ""]
            out.append(f"- Onde: {sc['where']}")
            if sc["address"]:
                out.append(f"- Endereço: `{sc['address']}`")
            out.append(f"- Disponibilidade: {' · '.join(badges)}")
            if sc["status"] == "gradual":
                out.append("- Observação: desligado por padrão; o Veddi habilita por empresa.")
            if sc["requires"]:
                out.append(f"- Requer: {sc['requires']}")
            if sc["module_page"]:
                price = f" (a partir de {brl(sc['module_price']['value'])}/{sc['module_price']['period']})" if sc["module_price"] else ""
                out.append(f"- Página no site: {sc['module_page']}{price}")
            out += [f"- {i}" for i in sc["items"]]
            out.append("")
    out += ["---", "", f"Fonte: {PANEL_URL} · VEDDI TECH LTDA, CNPJ {CNPJ}. Teste grátis: {SIGNUP}", ""]
    return "\n".join(out)


def llms_txt():
    out = [f"# Veddi\n\n> {SUMMARY}\n"]
    out.append(
        "Todas as páginas abaixo têm versão em Markdown: troque `.html` por `.md` "
        "(ou use `index.md` nas URLs que terminam em `/`), ou peça a URL normal com `Accept: text/markdown`. "
        f"O conteúdo completo está em [llms-full.txt]({BASE}/llms-full.txt).\n"
    )
    out.append("## Páginas principais\n")
    out.append(f"- [Início]({BASE}/): apresentação do sistema, comparativo com marketplaces e simulador de comissão")
    out.append(f"- [Preços]({PRICING_URL}): tabela completa de planos e add-ons, exemplos por operação e por número de filiais, o que está incluído e o que é cobrado à parte")
    out.append(f"- [Todos os módulos]({BASE}/modulos/): lista completa de funcionalidades da plataforma")
    out.append(f"- [Teste grátis]({SIGNUP}): cadastro com {TRIAL_DAYS} dias grátis, sem cartão")
    out.append(f"- [Acesso ao painel]({LOGIN}): login de quem já é cliente\n")
    for g in GROUPS:
        out.append(f"## Módulos: {g['title']}\n")
        for slug in g["slugs"]:
            m = MODULES[slug]
            tag = f" ({m['tag']['text']})" if m.get("tag") else ""
            out.append(f"- [{m['short']}]({BASE}/modulos/{slug}.html): {m['blurb']}{tag}")
        out.append("")
    out.append("## Para quem é\n")
    for slug, sg in SEGMENTS.items():
        out.append(f"- [{sg['short']}]({BASE}/segmentos/{slug}.html): {sg['card']}")
    out.append("\n## Telas e funcionalidades do painel\n")
    out.append(f"- [Mapa do painel]({PANEL_URL}): todas as telas e funcionalidades do painel e das páginas do cliente, "
               f"com onde achar cada uma, o que faz e a disponibilidade (disponível, módulo contratado ou em liberação gradual); "
               f"consulta também pelas ferramentas {', '.join(t['name'] for t in MCP_TOOLS if t['name'].endswith('screens') or t['name'].endswith('screen'))}")
    out.append("\n## Planos e preços\n")
    out.append(plans_markdown())
    out.append(f"- Tabela completa, exemplos e perguntas sobre cobrança: [Preços]({PRICING_URL})\n")
    out.append("## Empresa, contato e legal\n")
    out.append(f"- {COMPANY['legal_name']}, CNPJ {CNPJ}, {COMPANY['city']}/{COMPANY['region']}")
    out.append(f"- E-mail: {EMAIL}")
    out.append(f"- Telefone e WhatsApp: {COMPANY['phone_display']} ({WHATSAPP})")
    out += [f"- [{name}]({BASE}/{f})" for f, name in INSTITUTIONAL]
    out += [f"- [{name}]({BASE}/{f})" for f, name in LEGAL]
    out.append("\n## Optional\n")
    out.append(f"- [Conteúdo completo em Markdown]({BASE}/llms-full.txt): todas as páginas públicas num arquivo só")
    out.append(f"- [Sitemap]({BASE}/sitemap.xml)")
    out.append(f"- [Servidor MCP]({MCP_ENDPOINT}): público e somente leitura (Streamable HTTP, sem autenticação), "
               f"com as ferramentas {', '.join(t['name'] for t in MCP_TOOLS)}; "
               f"descrição em [server-card.json]({BASE}/.well-known/mcp/server-card.json)")
    return "\n".join(out) + "\n"


def llms_full(markdowns):
    head = f"# Veddi: conteúdo completo do site\n\n> {SUMMARY}\n\n## Planos e preços\n\n{plans_markdown()}\n"
    return head + "\n\n" + "\n\n---\n\n".join(markdowns + [panel_markdown()])


MCP_ENDPOINT = BASE + "/mcp"
MCP_VERSION = "1.0.0"
MCP_PROTOCOL = "2025-06-18"


def server_card():
    """Server card (/.well-known/mcp/server-card.json) do servidor MCP em mcp/index.php."""
    return {
        "version": "1.0",
        "protocolVersion": MCP_PROTOCOL,
        "serverInfo": {"name": "veddi", "title": "Veddi", "version": MCP_VERSION},
        "description": "Servidor MCP público e somente leitura do Veddi, sistema para restaurantes, lanchonetes "
                       "e delivery: planos e preços, módulos e tipos de negócio atendidos.",
        "iconUrl": BASE + "/assets/images/favicon/favicon-96x96.png",
        "documentationUrl": BASE + "/llms.txt",
        "transport": {"type": "streamable-http", "endpoint": MCP_ENDPOINT},
        "capabilities": {"tools": {"listChanged": False}},
        "authentication": {"required": False},
        "tools": [t["name"] for t in MCP_TOOLS],
        "resources": [BASE + "/llms.txt", BASE + "/llms-full.txt", BASE + "/sitemap.xml"],
        "webmcp": {"pages": "todas as páginas de " + BASE, "tools": [WEBMCP_PREFIX + t["name"] for t in MCP_TOOLS]},
    }


MCP_TOOLS = [
    {"name": "get_plans", "title": "Planos e preços",
     "description": "Planos, add-ons e preços públicos do Veddi (R$/mês), com teste grátis e taxa de ativação."},
    {"name": "list_modules", "title": "Listar módulos",
     "description": "Lista os módulos do Veddi (funcionalidades), com resumo, grupo, selo (add-on, incluído, em desenvolvimento) e link."},
    {"name": "get_module", "title": "Detalhar um módulo",
     "description": "Detalhes de um módulo: como funciona, recursos, observações, preço quando é add-on e link da página."},
    {"name": "list_segments", "title": "Listar tipos de negócio",
     "description": "Tipos de negócio atendidos (pizzaria, hamburgueria, rede de restaurantes...) com resumo e link."},
    {"name": "get_segment", "title": "Detalhar um tipo de negócio",
     "description": "Como o Veddi atende um tipo de negócio: resumo, módulos recomendados e perguntas frequentes."},
    {"name": "list_screens", "title": "Listar telas do painel",
     "description": "Telas e funcionalidades do painel e das páginas do cliente, com onde achar, resumo e disponibilidade "
                    "(disponível, módulo contratado ou em liberação gradual). Filtra por área, status ou novidades."},
    {"name": "get_screen", "title": "Detalhar uma tela do painel",
     "description": "Detalhes de uma tela ou funcionalidade: onde fica, endereço, o que faz, requisitos, disponibilidade e página do módulo."},
]


WEBMCP_PREFIX = "veddi_"


def tool_schema(name):
    """inputSchema JSON de cada ferramenta (igual no WebMCP; o mcp/index.php monta o mesmo)."""
    def obj(props, required=()):
        schema = {"type": "object", "properties": props, "additionalProperties": False}
        if required:
            schema["required"] = list(required)
        return schema
    if name == "list_modules":
        return obj({"group": {"type": "string", "description": "Filtra por grupo de módulos.",
                              "enum": [g["title"] for g in GROUPS]}})
    if name == "get_module":
        return obj({"slug": {"type": "string", "description": "Identificador do módulo (veja veddi_list_modules).",
                             "enum": [s for g in GROUPS for s in g["slugs"]]}}, ["slug"])
    if name == "get_segment":
        return obj({"slug": {"type": "string", "description": "Identificador do tipo de negócio (veja veddi_list_segments).",
                             "enum": list(SEGMENTS)}}, ["slug"])
    if name == "list_screens":
        return obj({
            "area": {"type": "string", "description": "Filtra por área do painel.", "enum": [a["title"] for a in PANEL_AREAS]},
            "status": {"type": "string", "description": "Filtra por disponibilidade.", "enum": ["disponivel", "addon", "gradual"]},
            "new": {"type": "boolean", "description": "true lista só as funcionalidades novas."},
        })
    if name == "get_screen":
        return obj({"slug": {"type": "string", "description": "Identificador da tela (veja veddi_list_screens).",
                             "enum": [sc["slug"] for _, sc in all_screens()]}}, ["slug"])
    return obj({})


WEBMCP_JS = """(() => {
    const TOOLS = %s;
    let data;
    const load = () => data || (data = fetch('/mcp/data.json').then((r) => r.json()));
    const out = (value, isError) => ({ content: [{ type: 'text', text: JSON.stringify(value) }], structuredContent: value, ...(isError ? { isError: true } : {}) });
    const pick = (o, keys) => Object.fromEntries(keys.filter((k) => k in o).map((k) => [k, o[k]]));
    const find = (list, slug, what) => { const item = list.find((x) => x.slug === slug); return item ? out(item) : out({ error: what + ' não encontrado: ' + slug }, true); };
    const RUN = {
      get_plans: async () => out((await load()).plans),
      list_modules: async ({ group } = {}) => out({ modules: (await load()).modules.filter((m) => !group || m.group === group).map((m) => pick(m, ['slug', 'name', 'group', 'summary', 'tag', 'status', 'url'])) }),
      get_module: async ({ slug } = {}) => find((await load()).modules, slug, 'Módulo'),
      list_segments: async () => out({ segments: (await load()).segments.map((s) => pick(s, ['slug', 'name', 'summary', 'url'])) }),
      get_segment: async ({ slug } = {}) => find((await load()).segments, slug, 'Tipo de negócio'),
      list_screens: async ({ area, status, new: isNew } = {}) => out({ screens: (await load()).screens.filter((s) => (!area || s.area === area) && (!status || s.status === status) && (isNew === undefined || s.new === isNew)).map((s) => pick(s, ['slug', 'name', 'area', 'where', 'summary', 'status', 'new'])) }),
      get_screen: async ({ slug } = {}) => find((await load()).screens, slug, 'Tela'),
    };
    const safe = (call) => { try { Promise.resolve(call()).catch(() => {}); } catch (_) {} };
    let done = false;
    const register = () => {
      if (done) return true;
      const tm = window.toolManager;
      if (typeof tm?.registerTool === 'function') {
        done = true;
        TOOLS.forEach(({ key, name, ...forModel }) => safe(() => tm.registerTool({ name, naturalLanguageProperties: forModel, execute: RUN[key] })));
        return true;
      }
      const mc = [document.modelContext, navigator.modelContext].find((c) => typeof c?.registerTool === 'function');
      if (!mc) return false;
      done = true;
      TOOLS.forEach(({ key, ...tool }) => safe(() => mc.registerTool({ ...tool, execute: RUN[key] })));
      return true;
    };
    if (!register()) {
      document.addEventListener('DOMContentLoaded', register, { once: true });
      window.addEventListener('load', register, { once: true });
    }
  })();"""


def webmcp_block():
    """Registro WebMCP inline no <head>: ferramentas somente leitura.

    Detecta o método registerTool, não só o objeto: window.toolManager (rascunho atual, campos em
    naturalLanguageProperties), document.modelContext (Chrome) ou navigator.modelContext (legado).
    """
    tools = [{
        "key": t["name"],
        "name": WEBMCP_PREFIX + t["name"],
        "description": t["description"] + " Somente leitura; dados públicos do site.",
        "inputSchema": tool_schema(t["name"]),
        "annotations": {"readOnlyHint": True},
    } for t in MCP_TOOLS]
    tools_js = json.dumps(tools, ensure_ascii=False).replace("</", "<\\/")
    return ("  <!-- WEBMCP:START (gerado por scripts/build_ai.py — não editar à mão) -->\n"
            "  <script>\n  /* WebMCP: ferramentas para agentes de IA no navegador; mesmos dados do servidor MCP em /mcp. */\n  "
            + WEBMCP_JS % tools_js + "\n  </script>\n  <!-- WEBMCP:END -->")


def mcp_data():
    """Dados servidos por mcp/index.php (somente o que já é público no site)."""
    plan_of = {p["module"]: p for p in PLANS if p["module"]}
    group_of = {s: g for g in GROUPS for s in g["slugs"]}
    modules = []
    for g in GROUPS:
        for slug in g["slugs"]:
            m = MODULES[slug]
            plan = plan_of.get(slug)
            modules.append({
                "slug": slug,
                "name": m["short"],
                "title": m["title"],
                "group": group_of[slug]["title"],
                "summary": m["blurb"],
                "tag": (m.get("tag") or {}).get("text"),
                "status": "em desenvolvimento" if (m.get("tag") or {}).get("kind") == "soon" else "disponível",
                "lead": m["lead"],
                "steps": [{"title": t, "text": x} for t, x in m.get("steps", [])],
                "features": m.get("features", []),
                "note": (m.get("note") or {}).get("text"),
                "price": ({"value": PRICES[plan["key"]], "currency": "BRL", "period": plan["unit"]} if plan else None),
                "url": f"{BASE}/modulos/{slug}.html",
                "markdown": f"{BASE}/modulos/{slug}.md",
            })
    segments = []
    for slug, sg in SEGMENTS.items():
        segments.append({
            "slug": slug,
            "name": sg["short"],
            "summary": sg["card"],
            "lead": sg["lead"],
            "modules": sg.get("modules", []),
            "faq": [{"question": q, "answer": a} for q, a in sg.get("faq", [])],
            "url": f"{BASE}/segmentos/{slug}.html",
            "markdown": f"{BASE}/segmentos/{slug}.md",
        })
    return {
        "server": {"name": "veddi", "title": "Veddi", "version": MCP_VERSION},
        "instructions": (
            "Dados públicos do Veddi, sistema para restaurantes, lanchonetes e delivery, em português. "
            "Use get_plans para preços, list_modules/get_module para funcionalidades e "
            "list_segments/get_segment para tipos de negócio e list_screens/get_screen para as telas e funcionalidades "
            "do painel, com a disponibilidade de cada uma (parte está em liberação gradual). Teste grátis: " + SIGNUP + ". "
            "Contato: " + EMAIL + " ou " + WHATSAPP + "."
        ),
        "tools": MCP_TOOLS,
        "plans": plans_data(),
        "groups": [g["title"] for g in GROUPS],
        "modules": modules,
        "segments": segments,
        "screen_areas": [a["title"] for a in PANEL_AREAS],
        "screens": panel_screens(),
        "contact": {"email": EMAIL, "whatsapp": WHATSAPP, "signup": SIGNUP, "site": BASE + "/"},
    }


def price_spec(price, unit=None, component="Subscription"):
    """UnitPriceSpecification: mensalidade (unit = "mês", "mês por filial"...) ou taxa única (unit=None)."""
    spec = {
        "@type": "UnitPriceSpecification",
        "price": price,
        "priceCurrency": "BRL",
        "priceComponentType": "https://schema.org/" + component,
    }
    if unit:
        spec.update({"billingDuration": "P1M", "unitCode": "MON", "unitText": unit})
    return spec


def offers_list():
    """Ofertas do JSON-LD SoftwareApplication (home e /precos.html), com período de cobrança."""
    offers = []
    for p in PLANS:
        prefix = "Plano mensal: " if p["key"] == "base" else f"Add-on ({p['unit']}): "
        extra = f" {TRIAL_DAYS} dias de teste grátis." if p["key"] == "base" else ""
        req = f" Requer {next(x['name'] for x in PLANS if x['key'] == p['requires'])}." if p["requires"] else ""
        offer = {
            "@type": "Offer",
            "name": p["name"],
            "price": str(PRICES[p["key"]]),
            "priceCurrency": "BRL",
            "description": prefix + p["note"][0].lower() + p["note"][1:] + req + extra,
            "url": f"{BASE}/modulos/{p['module']}.html" if p["module"] else PRICING_URL,
        }
        if p["key"] == "base":
            offer["priceSpecification"] = [
                price_spec(PRICES["base"], p["unit"]),
                price_spec(ACTIVATION_FEE, component="ActivationFee"),
            ]
        else:
            offer["priceSpecification"] = price_spec(PRICES[p["key"]], p["unit"])
        offers.append(offer)
        if p["key"] == "base":
            offers.append({
                "@type": "Offer",
                "name": "Filial adicional",
                "price": str(PRICES["branch"]),
                "priceCurrency": "BRL",
                "description": "Cada filial a mais no Plano Veddi, sem limite de filiais.",
                "url": BASE + "/segmentos/rede-de-restaurantes.html",
                "priceSpecification": price_spec(PRICES["branch"], "mês por filial"),
            })
    offers.append({
        "@type": "Offer",
        "name": "Teste grátis",
        "price": "0",
        "priceCurrency": "BRL",
        "description": f"{TRIAL_DAYS} dias grátis do Plano Veddi, com 1 filial e pedidos ilimitados, sem cartão de crédito.",
        "url": SIGNUP,
        "eligibleDuration": {"@type": "QuantitativeValue", "value": TRIAL_DAYS, "unitCode": "DAY"},
    })
    return offers


def offers_ld():
    body = json.dumps(offers_list(), ensure_ascii=False, indent=2)
    return '"offers": ' + body.replace("\n", "\n    ")


def plans_data():
    return {
        "currency": "BRL",
        "trial": f"{TRIAL_DAYS} dias grátis, sem cartão de crédito",
        "activationFee": ACTIVATION_FEE,
        "branchPrice": PRICES["branch"],
        "plans": [
            {
                "name": p["name"],
                "price": PRICES[p["key"]],
                "period": p["unit"],
                "type": "plano" if p["key"] == "base" else "add-on",
                **({"requires": next(x["name"] for x in PLANS if x["key"] == p["requires"])} if p["requires"] else {}),
                "note": p["note"],
                **({"url": f"{BASE}/modulos/{p['module']}.html"} if p["module"] else {}),
            }
            for p in PLANS
        ],
        "source": PRICING_URL,
    }


# ───────────────────────── sincronizações em arquivos existentes ─────────────────────────
HEAD_LINKS = [
    '<link rel="privacy-policy" href="/politica-privacidade.html" />',
    '<link rel="terms-of-service" href="/termos-de-uso.html" />',
]


def ensure_head(path, url_path):
    """No <head>: versão Markdown, páginas legais (RFC 6903) logo após o canonical e o WebMCP antes de </head>."""
    original = path.read_text(encoding="utf-8")
    html = re.sub(r'\n\s*<link rel="(?:alternate" type="text/markdown|privacy-policy|terms-of-service)"[^>]*>', "", original)
    tags = [f'<link rel="alternate" type="text/markdown" href="{md_path(url_path)}" />'] + HEAD_LINKS
    html, n = re.subn(r'(\n(\s*)<link rel="canonical"[^>]*>)',
                      lambda m: m.group(1) + "".join(f"\n{m.group(2)}{t}" for t in tags), html, count=1)
    if n != 1:
        sys.exit(f"{path}: <link rel=\"canonical\"> não encontrado")
    html = re.sub(r'\n\s*<!-- WEBMCP:START.*?<!-- WEBMCP:END -->', "", html, flags=re.S)
    html, n = re.subn(r'\n</head>', lambda _: "\n" + webmcp_block() + "\n</head>", html, count=1)
    if n != 1:
        sys.exit(f"{path}: </head> não encontrado")
    if html != original:
        path.write_text(html, encoding="utf-8")


def sync_offers():
    path = ROOT / "index.html"
    html = path.read_text(encoding="utf-8")
    new, n = re.subn(r'"offers": \[.*?\n    \]', lambda _: offers_ld(), html, count=1, flags=re.S)
    if n != 1:
        sys.exit('index.html: "offers" do JSON-LD SoftwareApplication não encontrado')
    if new != html:
        path.write_text(new, encoding="utf-8")


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding="utf-8") != content:
        path.write_text(content, encoding="utf-8")


def main():
    sync_offers()
    markdowns = []
    for path, url_path, _ in pages():
        ensure_head(path, url_path)
        md = page_markdown(path, url_path)
        write(ROOT / md_path(url_path).lstrip("/"), md)
        markdowns.append(md)
    write(ROOT / PANEL_MD, panel_markdown())
    write(ROOT / "llms.txt", llms_txt())
    write(ROOT / "llms-full.txt", llms_full(markdowns))
    write(ROOT / ".well-known" / "mcp" / "server-card.json",
          json.dumps(server_card(), ensure_ascii=False, indent=2) + "\n")
    write(ROOT / "mcp" / "data.json", json.dumps(mcp_data(), ensure_ascii=False, indent=1) + "\n")
    # por último: o lastmod depende do estado final dos arquivos
    write(ROOT / "sitemap.xml", sitemap())
    print(f"ok: {len(markdowns)} páginas em Markdown + llms.txt + llms-full.txt + server card + sitemap")


if __name__ == "__main__":
    main()
