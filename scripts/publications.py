"""Registry loading and HTML rendering for web-first DIO-MF preprints."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator


def publication_route(publication):
    slug = publication["web_publication"]["slug"]
    version = publication["version"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError(f"Invalid publication slug: {slug!r}")
    if not re.fullmatch(r"[0-9A-Za-z][0-9A-Za-z.+-]*", version):
        raise ValueError(f"Invalid publication version for URL: {version!r}")
    return f"publications/{slug}/{version}/"


def publication_full_text_route(publication):
    """Return the versioned full-text route when a manuscript is configured."""
    full_text = publication.get("full_text")
    if not full_text:
        return None
    route = full_text.get("route", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*/", route):
        raise ValueError(f"Invalid full-text route: {route!r}")
    return publication_route(publication) + route


def load_publication_records(data_root, registry, publication_schema):
    """Load and validate every manifest referenced by data/publications.json."""
    validator = Draft202012Validator(publication_schema)
    records = []
    ids = []
    manifests = []
    routes = []
    primary_count = 0
    data_root = Path(data_root).resolve()

    for entry in registry["records"]:
        manifest_path = (data_root / entry["manifest"]).resolve()
        if not manifest_path.is_relative_to(data_root):
            raise ValueError(
                f"Publication manifest escapes the data directory: {entry['manifest']}"
            )
        if manifest_path.suffix.lower() != ".json" or not manifest_path.is_file():
            raise ValueError(f"Publication manifest does not exist: {entry['manifest']}")

        with manifest_path.open("r", encoding="utf-8") as handle:
            manifest = json.load(handle)
        validator.validate(manifest)

        if manifest["id"] != entry["id"]:
            raise ValueError(
                f"Publication registry ID does not match manifest: {entry['manifest']}"
            )

        route = publication_route(manifest)
        ids.append(entry["id"])
        manifests.append(entry["manifest"])
        routes.append(route)
        primary_count += int(entry["primary"])

        if manifest["release_status"] == "released":
            if manifest["document_status"] != "released":
                raise ValueError(
                    f"Released publication {manifest['id']} must have document_status=released."
                )
            if not manifest.get("published_at"):
                raise ValueError(
                    f"Released publication {manifest['id']} must have a publication date."
                )
        elif manifest["document_status"] == "released":
            raise ValueError(
                f"Publication {manifest['id']} cannot be marked released while release_status is not released."
            )

        if manifest["archive"].get("enabled") and manifest["release_status"] != "released":
            raise ValueError(
                f"Zenodo archive cannot be enabled before publication {manifest['id']} is released."
            )

        records.append({
            "manifest": manifest,
            "primary": entry["primary"],
            "manifest_path": entry["manifest"],
            "route": route,
        })

    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate publication IDs in data/publications.json.")
    if len(manifests) != len(set(manifests)):
        raise ValueError("A publication manifest may only be registered once.")
    if len(routes) != len(set(routes)):
        raise ValueError("Duplicate publication URL paths.")
    if primary_count != 1:
        raise ValueError(
            "The publications registry must identify exactly one primary publication record."
        )
    return records


def publication_status_label(publication):
    if publication["release_status"] == "released":
        return "Published"
    if publication["release_status"] == "release_candidate":
        return "Release candidate"
    return "In development"


def render_html_list(items, ordered=False):
    if not items:
        return '<p class="note">Not specified.</p>'
    tag = "ol" if ordered else "ul"
    return (
        f"<{tag}>"
        + "".join(f"<li>{html.escape(str(item))}</li>" for item in items)
        + f"</{tag}>"
    )


def render_publication_metric(metric, render_math_equation, status_labels):
    latex = metric["equation"].get("latex")
    equation = (
        render_math_equation(latex)
        if latex
        else f'<p class="note">{html.escape(metric["equation"]["plain"])}</p>'
    )
    legend_rows = "".join(
        f'<tr><td><code>{html.escape(item["symbol"])}</code></td>'
        f'<td>{html.escape(item["description"])}</td></tr>'
        for item in metric["equation"]["legend"]
    )
    legend = (
        '<div class="table-wrap"><table><thead><tr><th>Symbol</th><th>Meaning</th></tr></thead>'
        f"<tbody>{legend_rows}</tbody></table></div>"
        if legend_rows
        else '<p class="note">No equation legend is specified.</p>'
    )
    return (
        f'<section class="publication-metric" id="metric-{html.escape(metric["slug"])}">'
        f'<h3>{html.escape(metric["id"])} — {html.escape(metric["name"])}</h3>'
        f'<p class="publication-meta">{html.escape(metric["area"])} · '
        f'{html.escape(status_labels[metric["status"]])}</p>'
        f'<p>{html.escape(metric["summary"])}</p>'
        f'<p><strong>What it observes:</strong> {html.escape(metric["phenomenon"])}</p>'
        f"<h4>Candidate equation</h4>{equation}"
        f"<h4>Equation legend</h4>{legend}"
        f"<h4>Equation notes</h4>{render_html_list(metric['equation']['notes'])}"
        f"<h4>Inputs</h4>{render_html_list(metric['inputs'])}"
        f"<h4>Calculation procedure</h4>{render_html_list(metric['calculation'], ordered=True)}"
        f"<h4>Outputs to preserve</h4>{render_html_list(metric['outputs'])}"
        f'<h4>Interpretation</h4><p><strong>May indicate:</strong> '
        f'{html.escape(metric["interpretation"]["may_indicate"])}</p>'
        f'<p><strong>Must not establish:</strong> '
        f'{html.escape(metric["interpretation"]["must_not_establish"])}</p>'
        f'<h4>Broader context</h4><p>{html.escape(metric["context"])}</p>'
        f'<p><strong>Identity layers:</strong> {html.escape(", ".join(metric["layers"]))}</p>'
        f'<h4>Relationships and cross-metric questions</h4>'
        f'<p><strong>Related metrics:</strong> '
        f'{html.escape(", ".join(metric["related_metrics"]) or "None specified")}</p>'
        f'<p><strong>Methods:</strong> '
        f'{html.escape(", ".join(metric["methods"]) or "None specified")}</p>'
        f'{render_html_list(metric["cross_metric_questions"])}'
        f'<h4>Open specification questions</h4>'
        f'{render_html_list(metric["open_questions"])}</section>'
    )


def render_publication_page_content(
    framework, metrics, methods, references, publication, render_math_equation, status_labels, site_config
):
    """Return page body, canonical path and head metadata for a publication record."""
    route = publication_route(publication)
    canonical_path = "/" + route
    author = publication.get("author", framework["author"])
    affiliation = str(author.get("affiliation") or "").strip()
    doi = publication.get("doi", {})
    doi_line = (
        f'<p><strong>DOI:</strong> '
        f'<a href="https://doi.org/{html.escape(doi["version"], quote=True)}">'
        f'{html.escape(doi["version"])}</a></p>'
        if doi.get("version")
        else ""
    )
    status = publication_status_label(publication)
    published_line = (
        f'<p><strong>Published:</strong> {html.escape(publication["published_at"])}</p>'
        if publication.get("published_at") else ""
    )
    body = [
        '<article class="publication-article">',
        '<header class="page-hero publication-hero">',
        '<p class="page-hero-kicker">Structured overview · DIO-MF preprint</p>',
        f'<h1>{html.escape(publication["title"])}</h1>',
        f'<p class="page-hero-lead">{html.escape(publication["subtitle"])}</p>',
        '<div class="page-hero-meta">',
        f'<p><strong>Author:</strong> '
        f'<a href="https://orcid.org/{html.escape(author["orcid"], quote=True)}">'
        f'{html.escape(author["name"])}</a></p>',
        (
            f'<p><strong>Affiliation:</strong> {html.escape(affiliation)}</p>'
            if affiliation else ""
        ),
        f'<p><strong>Version:</strong> {html.escape(publication["version"])}</p>',
        f'<p><strong>Status:</strong> {html.escape(status)}</p>',
        published_line,
        doi_line,
        '</div></header>',
        (
            '<nav class="publication-format-links" aria-label="Publication views">'
            '<span class="publication-format-label">Reading format</span>'
            '<span class="publication-format-current" aria-current="page">Structured overview</span>'
            '<a href="full-text/">Full-text manuscript</a>'
            '</nav>'
            if publication.get("full_text") else ""
        ),
        '<nav class="publication-toc" aria-label="Contents"><strong>On this page</strong><ol>',
        '<li><a href="#abstract">Abstract</a></li>',
        '<li><a href="#scope">Scope and research orientation</a></li>',
        '<li><a href="#principle">Methodological principle</a></li>',
        '<li><a href="#measurement-object">Object of measurement</a></li>',
        '<li><a href="#metric-observation">Metric observation and configuration</a></li>',
        '<li><a href="#metric-catalogue">Initial metric catalogue</a></li>',
        '<li><a href="#cross-metric">Cross-metric pattern analysis</a></li>',
        '<li><a href="#methods">Mathematical and computational methods</a></li>',
        '<li><a href="#references">References</a></li>',
        '<li><a href="#development">Development status</a></li>',
        '<li><a href="#next-steps">Next research steps</a></li>',
        '</ol></nav>',
        f'<section id="abstract"><h2>Abstract</h2>'
        f'<p class="publication-lead">{html.escape(framework["abstract"])}</p></section>',
        '<section id="scope"><h2>Scope and research orientation</h2><div class="mf-two-col">',
    ]
    for item in framework["research_orientations"]:
        body.append(
            f'<section class="publication-subsection"><h3>{html.escape(item["title"])}</h3>'
            f'<p>{html.escape(item["description"])}</p></section>'
        )
    body.extend([
        '</div></section>',
        '<section id="principle"><h2>Methodological principle</h2><blockquote>'
        f'<strong>{html.escape(framework["principle"]["en"])}</strong>'
        '</blockquote></section>',
        '<section id="commitments"><h2>Foundational commitments</h2>'
        f'{render_html_list(framework["commitments"])}</section>',
        '<section id="identity-layers"><h2>Identity representation layers</h2>'
        '<div class="mf-layer-grid">',
    ])
    for layer in framework["identity_layers"]:
        body.append(
            f'<article><h3>{html.escape(layer["title"])}</h3>'
            f'<p>{html.escape(layer["description"])}</p></article>'
        )
    body.append('</div></section>')

    for section in framework["paper_sections"]:
        section_id = section["id"]
        body.append(
            f'<section id="{html.escape(section_id)}">'
            f'<h2>{html.escape(section["title"])}</h2>'
            f'<p>{html.escape(section["body"])}</p>'
        )
        if section_id == "measurement-object":
            body.append(
                '<h3>Core measurement objects</h3><div class="table-wrap"><table>'
                '<thead><tr><th>Object</th><th>Role in the framework</th></tr></thead><tbody>'
                '<tr><td>Entity</td><td>The referent whose identity is being studied.</td></tr>'
                '<tr><td>Representation</td><td>A source-dependent expression or portrayal of an entity.</td></tr>'
                '<tr><td>Identity element</td><td>An identifiable claim, attribute, name, description, role, or identifier.</td></tr>'
                '<tr><td>Relation</td><td>A typed connection among entities, representations, sources, or identity elements.</td></tr>'
                '<tr><td>Source</td><td>The origin from which evidence is obtained.</td></tr>'
                '<tr><td>Observation</td><td>A time- and context-bounded measurement event.</td></tr>'
                '</tbody></table></div>'
            )
        if section_id == "metric-observation":
            body.append(
                '<p>The catalogue is provisional. Inclusion means that a metric is a candidate '
                'for specification and study; it does not imply empirical validation.</p>'
            )
        body.append('</section>')
        if section_id == "metric-observation":
            body.append('<section id="metric-catalogue"><h2>Initial metric catalogue</h2>')
            body.extend(
                render_publication_metric(metric, render_math_equation, status_labels)
                for metric in metrics
            )
            body.append('</section>')

    body.append(
        '<section id="methods"><h2>Mathematical and computational methods</h2>'
        '<p>A method is a mathematical or computational procedure used within a metric. '
        'A method is not itself a DIO-MF metric, and may support more than one metric.</p>'
    )
    for method in methods:
        formula = (
            render_math_equation(method["formula"])
            if method.get("formula")
            else ""
        )
        body.append(
            f'<section class="publication-subsection"><h3>{html.escape(method["name"])}</h3>'
            f'<p>{html.escape(method["description"])}</p>{formula}'
            f'<p><strong>Used by:</strong> {html.escape(", ".join(method["used_by"]))}</p>'
            f'<h4>Methodological considerations</h4>'
            f'{render_html_list(method["considerations"])}</section>'
        )
    body.append('</section>')

    body.append(
        '<section id="references"><h2>References and related DIO/ODI works</h2>'
        '<p>The initial reference registry records the DIO/ODI framework relationship. '
        'Individual metric constructs and calculation methods require targeted literature review '
        'before this draft is treated as a literature-grounded or empirically validated methodology.</p>'
        '<ol class="references">'
    )
    for reference in references:
        author_names = ", ".join(reference["authors"])
        doi_link = (
            f' <a href="https://doi.org/{html.escape(reference["doi"], quote=True)}">'
            f'https://doi.org/{html.escape(reference["doi"])}</a>'
            if reference.get("doi")
            else ""
        )
        body.append(
            f'<li>{html.escape(author_names)} ({html.escape(str(reference["year"]))}). '
            f'<cite>{html.escape(reference["title"])}</cite>. '
            f'<a href="{html.escape(reference["url"], quote=True)}">'
            f'{html.escape(reference["url"])}</a>.{doi_link}</li>'
        )
    body.append('</ol></section>')
    body.append(
        '<section id="next-steps"><h2>Next research steps</h2>'
        '<p>This initial version establishes the data model, methodological architecture, and '
        'provisional metric/method inventories. It does not claim that all listed metrics are '
        'operationally specified or empirically validated.</p>'
        '<p>The next stages are to complete metric-specific operational contracts, review the '
        'literature supporting each construct and calculation method, define evaluation datasets '
        'and ground truth where applicable, test repeatability, and record comparability conditions. '
        'Results should continue to preserve metric configurations and cross-metric patterns rather '
        'than collapsing them into a single index.</p></section></article>'
    )

    structured_data = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "headline": publication["title"],
        "name": publication["title"],
        "version": publication["version"],
        "description": framework["abstract"],
        "author": {
            "@type": "Person",
            "name": author["name"],
            "sameAs": f'https://orcid.org/{author["orcid"]}',
        },
        "url": site_config["site_url"].rstrip("/") + canonical_path,
    }
    if affiliation:
        structured_data["author"]["affiliation"] = {
            "@type": "Organization",
            "name": affiliation,
        }
    if doi.get("version"):
        structured_data["identifier"] = "https://doi.org/" + doi["version"]
    if publication.get("published_at"):
        structured_data["datePublished"] = publication["published_at"]
    head_extra = (
        '<script type="application/ld+json">'
        + json.dumps(structured_data, ensure_ascii=False).replace("</", "<\\/")
        + "</script>"
    )
    return {
        "title": publication["title"],
        "body": "".join(body),
        "canonical_path": canonical_path,
        "description": framework["abstract"],
        "head_extra": head_extra,
        "base": "../../../",
        "body_class": "page--publication",
    }


def render_publications_index_content(registry, publication_records):
    cards = []
    for record in publication_records:
        publication = record["manifest"]
        title = html.escape(publication["title"])
        subtitle = html.escape(publication["subtitle"])
        version = html.escape(publication["version"])
        status = publication_status_label(publication)
        href = record["route"].removeprefix("publications/")
        # Keep the publication title descriptive; the two representation links
        # below are the explicit, separate navigation actions for this record.
        heading = f"<h2>{title}</h2>"
        published_line = (
            f'<p class="publication-card-meta">Published: {html.escape(publication["published_at"])}</p>'
            if publication.get("published_at") else ""
        )
        cards.append(
            '<article class="publication-card">'
            f'<div class="publication-card-top"><span class="publication-version">v{version}</span>'
            f'<span class="publication-status">{html.escape(status)}</span></div>'
            f'{heading}<p class="publication-subtitle">{subtitle}</p>'
            f'<p class="publication-card-meta">Author: {html.escape(publication["author"]["name"])}'
            + (
                f' · Affiliation: {html.escape(publication["author"]["affiliation"])}'
                if publication["author"].get("affiliation") else ""
            )
            + f' · Version {version}</p>'
            f'{published_line}'
            '<div class="publication-format-links" role="group" aria-label="Publication representations">'
            f'<a class="publication-format-button" href="{html.escape(href, quote=True)}">'
            '<span class="publication-format-button-title">Structured overview</span>'
            '</a>'
            + (
                f'<a class="publication-format-button" href="{html.escape(href + publication["full_text"]["route"], quote=True)}">'
                '<span class="publication-format-button-title">Full-text</span>'
                '</a>'
                if publication.get("full_text") else ""
            )
            + '</div></article>'
        )
    return (
        '<section class="page-hero"><p class="page-hero-kicker">DIO-MF research output</p>'
        f'<h1>{html.escape(registry["title"])}</h1>'
        f'<p class="page-hero-lead">{html.escape(registry["description"])}</p></section>'
        '<section class="publication-list" aria-label="Publication records">'
        + "".join(cards)
        + '</section>'
    )


def export_publications_index(publication_records):
    return {
        "schema_version": "1.0.0",
        "records": [
            {
                "id": item["manifest"]["id"],
                "title": item["manifest"]["title"],
                "version": item["manifest"]["version"],
                "release_status": item["manifest"]["release_status"],
                "document_status": item["manifest"]["document_status"],
                "web_path": "/" + item["route"],
                "full_text_path": (
                    "/" + item["route"] + item["manifest"]["full_text"]["route"]
                    if item["manifest"].get("full_text") else None
                ),
            }
            for item in publication_records
        ],
    }
