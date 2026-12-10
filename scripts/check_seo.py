#!/usr/bin/env python3
"""Valida os requisitos básicos de SEO de todas as páginas públicas."""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
BASE = "https://veddi.com.br"


def public_pages():
    return [
        ROOT / "index.html",
        *sorted((ROOT / "modulos").glob("*.html")),
        *sorted((ROOT / "segmentos").glob("*.html")),
        *sorted(ROOT.glob("politica-*.html")),
        ROOT / "termos-de-uso.html",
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
    target = ROOT / clean.lstrip("/") if clean.startswith("/") else page.parent / clean
    return target / "index.html" if clean.endswith("/") else target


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

    if errors:
        print(f"SEO: {len(errors)} erro(s) em {len(pages)} páginas")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"SEO: ok — {len(pages)} páginas e {len(locations)} URLs validadas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
