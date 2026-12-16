#!/usr/bin/env python3
"""Build Czech publication views from the complete localized manuscript."""
from __future__ import annotations

import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build import html_page, load_site_config, STATUS_CS, render_math_equation, inject_language_switch
from markdown_to_html import normalize_full_text_markdown, render_markdown_document
from publications import publication_route, publication_full_text_route


def _section(markdown: str, heading: str, next_heading: str) -> str:
    start = markdown.find(heading)
    if start < 0:
        raise ValueError(f"Missing manuscript section: {heading}")
    start += len(heading)
    end = markdown.find(next_heading, start)
    if end < 0:
        raise ValueError(f"Missing manuscript boundary: {next_heading}")
    return markdown[start:end].strip()


def _language_alternates(site_url: str, english_path: str) -> str:
    en = site_url.rstrip("/") + english_path
    cs = site_url.rstrip("/") + "/cs" + english_path
    return (
        f'<link rel="alternate" hreflang="en" href="{html.escape(en, quote=True)}">'
        f'<link rel="alternate" hreflang="cs" href="{html.escape(cs, quote=True)}">'
    )


def render_czech_publication_site(framework, metrics, methods, references, publication, markdown, site_config):
    """Return all Czech publication routes without English-content fallback."""
    site_url = site_config["site_url"].rstrip("/")
    route = publication_route(publication)
    full_route = publication_full_text_route(publication)
    if not full_route:
        raise ValueError("The primary publication has no configured full-text route.")
    cs_overview_path = "/cs/" + route
    cs_full_path = "/cs/" + full_route
    en_overview_path = "/" + route
    en_full_path = "/" + full_route
    index_path = "/cs/publications/"

    title_match = re.search(r"(?m)^# (.+)$", markdown)
    subtitle_match = re.search(r"(?m)^## (.+)$", markdown)
    if not title_match or not subtitle_match:
        raise ValueError("The Czech manuscript must contain a title and subtitle.")
    manuscript_title = title_match.group(1).strip()
    manuscript_subtitle = subtitle_match.group(1).strip()
    abstract = _section(markdown, "## Abstrakt", "**Klíčová slova:**")
    keywords_match = re.search(r"(?m)^\*\*Klíčová slova:\*\* (.+)$", markdown)
    keywords = keywords_match.group(1).strip() if keywords_match else ""

    cs_config = json.loads(json.dumps(site_config))
    cs_config["site_name"] = "Metodika měření DIO"
    primary_labels = {
        "reference-model": "Referenční model DIO/ODI",
        "reference-vocabulary": "Referenční slovník",
        "application-mappings": "Aplikační mapování",
        "corpus-metadata": "Metadata korpusu",
        "research-genealogy": "Genealogie výzkumu",
        "external-reception": "Externí ohlasy",
        "semantic-change-feed": "Přehled sémantických změn",
        "methodology": "Metodika měření",
        "mcp": "MCP",
        "dio-odi-hub": "Centrum DIO/ODI",
    }
    for item in cs_config["primary_navigation"]["items"]:
        item["label"] = primary_labels.get(item["id"], item["label"])
    cs_config["project_navigation"]["items"] = [
        {"id": "overview", "label": "Přehled", "href": site_url + "/cs/"},
        {"id": "metrics", "label": "Metriky", "href": site_url + "/cs/metrics/"},
        {"id": "methods", "label": "Metody", "href": site_url + "/cs/methods/"},
        {"id": "publications", "label": "Publikace", "href": site_url + index_path},
        {"id": "repository", "label": "GitHub", "href": "https://github.com/dan-beranek/dio-measurement-framework", "external": False},
    ]

    version = html.escape(publication["version"])
    author = html.escape(publication["author"]["name"])
    orcid = html.escape(publication["author"]["orcid"], quote=True)
    date = html.escape(publication.get("published_at", ""))
    doi_url = publication.get("doi", {}).get("version_url")
    doi_link = (f'<p class="publication-card-meta">DOI: <a href="{html.escape(doi_url, quote=True)}">{html.escape(doi_url)}</a></p>' if doi_url else "")
    full_link = f'<a href="{html.escape(site_url + cs_full_path, quote=True)}">Úplný text rukopisu</a>'
    overview_link = f'<a href="{html.escape(site_url + cs_overview_path, quote=True)}">Strukturovaný přehled</a>'
    index_body = (
        '<section class="page-hero"><p class="page-hero-kicker">Výzkumný výstup DIO-MF</p>'
        '<h1>Publikace</h1><p class="page-hero-lead">Česká jazyková verze metodologického preprintu DIO-MF 0.1.0.</p></section>'
        '<article class="publication-card"><div class="publication-card-top">'
        f'<span class="publication-version">v{version}</span><span class="publication-status">Česká verze</span></div>'
        f'<h2>{html.escape(manuscript_title)}</h2><p class="publication-subtitle">{html.escape(manuscript_subtitle)}</p>'
        f'<p class="publication-card-meta">Autor: {author} · Verze {version}</p>'
        f'<p class="publication-card-meta">Původní publikace: {date}</p>'
        f'{doi_link}'
        '<div class="publication-format-links" role="group" aria-label="Publikační reprezentace">'
        f'<a class="publication-format-button" href="{html.escape(cs_overview_path.removeprefix("/cs/publications/"), quote=True)}">'
        '<span class="publication-format-button-title">Strukturovaný přehled</span></a>'
        f'<a class="publication-format-button" href="{html.escape(cs_overview_path.removeprefix("/cs/publications/") + publication["full_text"]["route"], quote=True)}">'
        '<span class="publication-format-button-title">Úplný text</span></a></div></article>'
    )
    index_head = _language_alternates(site_url, "/publications/")
    index_page = html_page(
        "Publikace", index_body, cs_config, "publications", index_path, "../..",
        description="Česká jazyková verze úplného rukopisu DIO Measurement Methodology 0.1.0.",
        head_extra=index_head, body_class="page--publications", lang="cs"
    )

    status_rows = "".join(
        f'<tr><td><strong>{html.escape(item["id"])}</strong></td>'
        f'<td>{html.escape(item["name"])}</td>'
        f'<td>{html.escape(STATUS_CS[item["status"]])}</td>'
        f'<td>{html.escape(item["summary"])}</td></tr>'
        for item in metrics
    )
    method_rows = "".join(
        f'<li><strong>{html.escape(item["name"])}</strong> — {html.escape(item["description"])}</li>'
        for item in methods
    )
    reference_rows = "".join(
        (
            f'<li><span>{html.escape("; ".join(item["authors"]))}</span> '
            f'({html.escape(str(item["year"]))}). '
            f'<em>{html.escape(item["title"])}</em>. '
            f'<a href="{html.escape(item["url"], quote=True)}">'
            f'{html.escape("DOI: " + item["doi"] if item.get("doi") else "Otevřít zdroj")}</a>.'
            + (
                f'<p>{html.escape("Koncepční a sémantický základ v rámci výzkumného korpusu DIO/ODI.")}</p>'
                if item["id"] == "dio-odi-reference-model" else ""
            )
            + '</li>'
        )
        for item in references
    )
    overview_body = (
        '<article class="publication-article"><header class="page-hero publication-hero">'
        '<p class="page-hero-kicker">Strukturovaný přehled · metodologický preprint DIO-MF</p>'
        f'<h1>{html.escape(manuscript_title)}</h1><p class="page-hero-lead">{html.escape(manuscript_subtitle)}</p>'
        '<div class="page-hero-meta">'
        f'<p><strong>Autor:</strong> <a href="https://orcid.org/{orcid}">{author}</a></p>'
        f'<p><strong>Verze:</strong> {version}</p><p><strong>Redakční revize:</strong> 10</p>'
        f'<p><strong>Původní datum publikace:</strong> {date}</p>'
        + (f'<p><strong>DOI:</strong> <a href="{html.escape(doi_url, quote=True)}">{html.escape(doi_url)}</a></p>' if doi_url else "")
        + '<p><strong>Referenční model:</strong> <a href="https://doi.org/10.5281/zenodo.24085589">10.5281/zenodo.24085589</a></p>'
        '</div></header>'
        '<nav class="publication-format-links" aria-label="Publikační pohledy">'
        '<span class="publication-format-current" aria-current="page">Strukturovaný přehled</span>'
        f'<a href="full-text/">Úplný text rukopisu</a></nav>'
        '<section id="abstract"><h2>Abstrakt</h2><p class="publication-lead">'
        f'{html.escape(abstract)}</p></section>'
        '<section id="keywords"><h2>Klíčová slova</h2><p>'
        f'{html.escape(keywords)}</p></section>'
        '<section id="principle"><h2>Metodologický princip</h2><blockquote><strong>'
        f'{html.escape(framework["principle"])}</strong></blockquote></section>'
        '<section id="scope"><h2>Rozsah a výzkumná orientace</h2>'
        f'<p>{html.escape(framework["abstract"])}</p><div class="mf-two-col">'
        + "".join(
            f'<section><h3>{html.escape(item["title"])}</h3><p>{html.escape(item["description"])}</p></section>'
            for item in framework["research_orientations"]
        )
        + '</div></section><section id="layers"><h2>Vrstvy reprezentace</h2><div class="mf-layer-grid">'
        + "".join(
            f'<article><h3>{html.escape(item["title"])}</h3><p>{html.escape(item["description"])}</p></article>'
            for item in framework["identity_layers"]
        )
        + '</div></section><section id="metrics"><h2>Katalog dvanácti specifikací metrik</h2>'
        '<p>Stavy vyjadřují zralost specifikace. Žádná z metrik není v této verzi klasifikována jako provozní nebo validovaná pro deklarovaný rozsah.</p>'
        '<div class="table-wrap"><table><thead><tr><th>ID</th><th>Metrika</th><th>Stav</th><th>Primární popis</th></tr></thead>'
        f'<tbody>{status_rows}</tbody></table></div></section>'
        '<section id="methods"><h2>Matematické a výpočetní metody</h2><ul>'
        f'{method_rows}</ul></section>'
        '<section id="references"><h2>Literatura a související zdroje</h2><ol>'
        f'{reference_rows}</ol></section>'
        '<section id="cmpa"><h2>Analýza vzorců napříč metrikami (CMPA)</h2>'
        '<p>CMPA je samostatná analytická vrstva pro zkoumání vztahů mezi konfiguracemi metrik. Není další metrikou, kompozitním skóre ani žebříčkem. Její výstupy zůstávají popisné nebo hypotézotvorné, dokud nejsou podpořeny samostatným konfirmačním designem.</p></section>'
        '<section id="validation"><h2>Validace a omezení</h2>'
        '<p>Rovnice ani funkční implementace samy o sobě nedokládají validitu konstruktu. Specifikace vyžadují operacionalizaci a metrikově i kontextově specifickou validaci. Syntetická demonstrace CMPA není empirickou validací.</p></section>'
        '<section id="next"><h2>Úplný text</h2>'
        f'<p>Úplná česká verze včetně metodologického argumentu, syntetické demonstrace, literatury, přílohy a kanonických rovnic je dostupná jako {full_link}.</p>'
        f'<p>Odpovídající anglická verze: <a href="{html.escape(site_url + en_full_path, quote=True)}">Full-text manuscript</a>.</p></section></article>'
    )
    structured_data = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "headline": manuscript_title,
        "name": manuscript_title,
        "version": publication["version"],
        "inLanguage": "cs",
        "identifier": doi_url,
        "isBasedOn": site_url + en_overview_path,
        "author": {"@type": "Person", "name": publication["author"]["name"], "sameAs": f"https://orcid.org/{publication['author']['orcid']}"},
        "url": site_url + cs_overview_path,
        "datePublished": publication.get("published_at"),
    }
    structured_head = _language_alternates(site_url, en_overview_path) + (
        (f'<meta name="citation_doi" content="{html.escape(doi_url, quote=True)}">' if doi_url else "")
        + '<script type="application/ld+json">' + json.dumps(structured_data, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    )
    overview_page = html_page(
        manuscript_title + " — Strukturovaný přehled", overview_body, cs_config,
        "publications", cs_overview_path, "../../../..",
        description=abstract, head_extra=structured_head,
        body_class="page--publication", lang="cs"
    )

    prepared = normalize_full_text_markdown(markdown)
    rendered, toc = render_markdown_document(prepared)
    full_body = (
        '<nav class="publication-format-links" aria-label="Publikační pohledy">'
        '<a href="../">Strukturovaný přehled</a>'
        '<span class="publication-format-current" aria-current="page">Úplný text rukopisu</span>'
        '</nav>' + toc + '<article class="full-text-document">' + rendered + '</article>'
    )
    full_head = _language_alternates(site_url, en_full_path) + (
        '<meta name="citation_title" content="' + html.escape(manuscript_title, quote=True) + '">'
        '<meta name="citation_author" content="' + author + '">'
        '<meta name="citation_publication_date" content="' + html.escape(date, quote=True) + '">'
        '<meta name="citation_language" content="cs">'
    )
    full_page = html_page(
        manuscript_title + " — Úplný text rukopisu", full_body, cs_config,
        "publications", cs_full_path, "../../../../..",
        description=abstract, head_extra=full_head,
        body_class="page--full-text", lang="cs"
    )

    return {
        "cs/publications/index.html": index_page,
        "cs/" + route + "index.html": overview_page,
        "cs/" + full_route + "index.html": full_page,
    }


def _update_sitemap(path: Path, site_url: str, routes: list[str]) -> None:
    namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
    xhtml = "http://www.w3.org/1999/xhtml"
    ET.register_namespace("", namespace)
    ET.register_namespace("xhtml", xhtml)
    tree = ET.parse(path)
    root = tree.getroot()
    entries = {}
    for node in root.findall(f"{{{namespace}}}url"):
        loc = node.find(f"{{{namespace}}}loc")
        if loc is not None and loc.text:
            entries[loc.text] = node
    for route in routes:
        en_url = site_url + route
        cs_url = site_url + "/cs" + route
        en_node = entries.get(en_url)
        if en_node is None:
            en_node = ET.SubElement(root, f"{{{namespace}}}url")
            ET.SubElement(en_node, f"{{{namespace}}}loc").text = en_url
            entries[en_url] = en_node
        cs_node = entries.get(cs_url)
        if cs_node is None:
            cs_node = ET.SubElement(root, f"{{{namespace}}}url")
            ET.SubElement(cs_node, f"{{{namespace}}}loc").text = cs_url
            entries[cs_url] = cs_node
        for node, language, target in ((en_node, "en", en_url), (en_node, "cs", cs_url),
                                       (cs_node, "en", en_url), (cs_node, "cs", cs_url)):
            exists = any(
                link.attrib.get("hreflang") == language and link.attrib.get("href") == target
                for link in node.findall(f"{{{xhtml}}}link")
            )
            if not exists:
                ET.SubElement(node, f"{{{xhtml}}}link", {"rel": "alternate", "hreflang": language, "href": target})
    tree.write(path, encoding="utf-8", xml_declaration=True)


def apply_czech_publication_outputs(pages: dict[str, str], build_site: Path, site_url: str) -> None:
    for relative, document in pages.items():
        target = build_site / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(document, encoding="utf-8")

    # Add a publication entry to the project navigation on every existing Czech route.
    for target in (build_site / "cs").rglob("*.html"):
        if target.relative_to(build_site).as_posix().startswith("cs/publications/"):
            continue
        document = target.read_text(encoding="utf-8")
        github = '<a href="https://github.com/dan-beranek/dio-measurement-framework">GitHub</a>'
        if github in document and 'href="' + site_url + '/cs/publications/"' not in document:
            document = document.replace(
                github,
                f'<a href="{site_url}/cs/publications/">Publikace</a>' + github
            )
            target.write_text(document, encoding="utf-8")

    # Put the visible EN/CZ switch on every paired publication route.
    publication_routes = (
        "/publications/",
        "/publications/dio-measurement-framework/0.1.0/",
        "/publications/dio-measurement-framework/0.1.0/full-text/",
    )
    for route in publication_routes:
        for language in ("en", "cs"):
            relative = ("/cs" + route if language == "cs" else route).lstrip("/")
            target = build_site / relative / "index.html"
            if target.is_file():
                document = target.read_text(encoding="utf-8")
                document = inject_language_switch(document, site_url, route, language)
                target.write_text(document, encoding="utf-8")

    # Add reciprocal language alternates to the English publication pages.
    for route in ("/publications/", "/publications/dio-measurement-framework/0.1.0/",
                  "/publications/dio-measurement-framework/0.1.0/full-text/"):
        target = build_site / route.lstrip("/") / "index.html"
        if target.is_file():
            document = target.read_text(encoding="utf-8")
            alternates = _language_alternates(site_url, route)
            if 'hreflang="cs"' not in document:
                document = document.replace("</head>", alternates + "</head>")
                target.write_text(document, encoding="utf-8")

    routes = [
        "/publications/",
        "/publications/dio-measurement-framework/0.1.0/",
        "/publications/dio-measurement-framework/0.1.0/full-text/",
    ]
    sitemap = build_site / "sitemap.xml"
    if sitemap.is_file():
        _update_sitemap(sitemap, site_url, routes)

    for name in ("llms.txt", "llms-full.txt"):
        target = build_site / "cs" / name
        if target.is_file():
            current = target.read_text(encoding="utf-8")
            if "## Publikace" not in current:
                current += (
                    "\n## Publikace\n\n"
                    f"- Přehled publikací: {site_url}/cs/publications/\n"
                    f"- Strukturovaný přehled DIO-MF 0.1.0: {site_url}/cs/publications/dio-measurement-framework/0.1.0/\n"
                    f"- Úplný český text rukopisu: {site_url}/cs/publications/dio-measurement-framework/0.1.0/full-text/\n"
                )
            target.write_text(current, encoding="utf-8")


def main() -> int:
    from build import read_json

    framework = read_json(ROOT / "locales/cs/framework.json")
    metrics = read_json(ROOT / "locales/cs/metric-specifications.json")["metrics"]
    methods = read_json(ROOT / "locales/cs/methods.json")["methods"]
    references = read_json(ROOT / "data/references.json")
    publication = read_json(ROOT / "data/publication.json")
    markdown = (ROOT / "publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.cs.md").read_text(encoding="utf-8")
    build_dir = ROOT / "build"
    build_dir.mkdir(parents=True, exist_ok=True)
    (build_dir / "cs-full-text-source.md").write_text(markdown, encoding="utf-8")
    (build_dir / "cs-full-text.md").write_text(
        normalize_full_text_markdown(markdown), encoding="utf-8"
    )
    site_config = load_site_config()
    pages = render_czech_publication_site(
        framework, metrics, methods, references, publication, markdown, site_config
    )
    build_site = ROOT / "build/site"
    if not build_site.is_dir():
        raise FileNotFoundError("Run scripts/build.py before building Czech publication routes.")
    apply_czech_publication_outputs(pages, build_site, site_config["site_url"].rstrip("/"))
    print(f"Generated {len(pages)} Czech publication routes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
