#!/usr/bin/env python3
"""Validate canonical DIO-MF JSON and generate Markdown, paper, JSON exports and frontend."""
from __future__ import annotations
import argparse, hashlib, html, json, shutil, sys
from pathlib import Path
from urllib.parse import urljoin, urlparse
from jsonschema import Draft202012Validator
from site_metadata import generate_discovery, render_head
from publications import (
    export_publications_index,
    load_publication_records,
    publication_full_text_route,
    render_publication_page_content,
    render_publications_index_content,
)
from markdown_to_html import normalize_full_text_markdown, render_markdown_document
from build_vocabulary import build as build_vocabulary

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
BUILD = ROOT / "build"
STATUS = {
    "candidate": "Candidate",
    "operationalization_required": "Operationalization required",
    "experimental": "Experimental",
    "operational": "Operational",
    "validated_for_declared_scope": "Validated for declared scope",
}

def read_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)

def validate_czech_locales(framework, metrics, methods):
    """Validate Czech translation coverage without mutating canonical records."""
    locale_framework = read_json(ROOT / "locales" / "cs" / "framework.json")
    locale_metrics = read_json(ROOT / "locales" / "cs" / "metrics.json")
    locale_methods = read_json(ROOT / "locales" / "cs" / "methods.json")
    locale_specs = read_json(ROOT / "locales" / "cs" / "metric-specifications.json")

    for label, payload in (
        ("framework", locale_framework),
        ("metrics", locale_metrics),
        ("methods", locale_methods),
        ("metric specifications", locale_specs),
    ):
        if payload.get("schema_version") != "1.0.0" or payload.get("locale") != "cs":
            raise ValueError(f"Invalid Czech localization metadata in {label}.")

    expected_metric_ids = {item["id"] for item in metrics}
    expected_method_ids = {item["id"] for item in methods}
    catalog_ids = {item["id"] for item in locale_metrics.get("metrics", [])}
    spec_records = locale_specs.get("metrics", [])
    spec_ids = {item.get("id") for item in spec_records}
    method_records = locale_methods.get("methods", [])
    method_ids = {item.get("id") for item in method_records}

    if catalog_ids != expected_metric_ids:
        raise ValueError("Czech metric catalogue does not cover the canonical metric IDs exactly.")
    if spec_ids != expected_metric_ids or len(spec_records) != len(expected_metric_ids):
        raise ValueError("Czech metric specifications do not cover the canonical metric IDs exactly.")
    if method_ids != expected_method_ids or len(method_records) != len(expected_method_ids):
        raise ValueError("Czech methods catalogue does not cover the canonical method IDs exactly.")

    if locale_framework.get("title") != "Metodika měření DIO":
        raise ValueError("Czech framework title is missing.")
    if not locale_framework.get("abstract") or not locale_framework.get("principle"):
        raise ValueError("Czech framework abstract or methodological principle is missing.")

    for canonical in metrics:
        localized = next(item for item in spec_records if item["id"] == canonical["id"])
        localized_catalog = next(item for item in locale_metrics["metrics"] if item["id"] == canonical["id"])
        required_name_prefix = canonical["name"] + " ("
        if not localized["name"].startswith(required_name_prefix):
            raise ValueError(f"Czech metric {canonical['id']} must retain its canonical English name before the Czech translation.")
        if not localized_catalog["name"].startswith(required_name_prefix):
            raise ValueError(f"Czech metric catalogue entry {canonical['id']} must retain its canonical English name.")
        if set(localized) != set(canonical):
            raise ValueError(f"Czech metric {canonical['id']} has a different field contract.")
        for key in ("id", "slug", "status", "order", "layers", "methods", "related_metrics"):
            if localized[key] != canonical[key]:
                raise ValueError(f"Czech metric {canonical['id']} changes canonical field {key}.")
        if set(localized["equation"]) != set(canonical["equation"]):
            raise ValueError(f"Czech metric {canonical['id']} changes the equation field contract.")
        for key in ("type", "latex"):
            if localized["equation"][key] != canonical["equation"][key]:
                raise ValueError(f"Czech metric {canonical['id']} changes equation {key}.")
        canonical_symbols = [item["symbol"] for item in canonical["equation"]["legend"]]
        localized_symbols = [item["symbol"] for item in localized["equation"]["legend"]]
        if localized_symbols != canonical_symbols:
            raise ValueError(f"Czech metric {canonical['id']} changes equation legend symbols.")
        for key in ("name", "area", "summary", "phenomenon", "context"):
            if not str(localized.get(key, "")).strip():
                raise ValueError(f"Czech metric {canonical['id']} has an empty {key} translation.")

    for canonical in methods:
        localized = next(item for item in method_records if item["id"] == canonical["id"])
        for key in ("id", "formula", "used_by"):
            if localized.get(key) != canonical.get(key):
                raise ValueError(f"Czech method {canonical['id']} changes canonical field {key}.")
        required_name_prefix = canonical["name"] + " ("
        if not localized["name"].startswith(required_name_prefix):
            raise ValueError(f"Czech method {canonical['id']} must retain its canonical English name before the Czech translation.")
        for key in ("name", "description", "category"):
            if not str(localized.get(key, "")).strip():
                raise ValueError(f"Czech method {canonical['id']} has an empty {key} translation.")

def load_site_config():
    config = read_json(ROOT / "site" / "site.json")
    if config.get("site_id") != "measurement-framework":
        raise ValueError("Unexpected site configuration identifier.")
    navigation = config.get("primary_navigation", {})
    source_site_url = navigation.get("source_site_url")
    parsed_source_url = urlparse(source_site_url or "")
    if (
        parsed_source_url.scheme not in {"http", "https"}
        or not parsed_source_url.netloc
        or not source_site_url.endswith("/")
    ):
        raise ValueError("Primary navigation source_site_url must be an absolute site URL ending in '/'.")
    items = navigation.get("items", [])
    item_ids = [item.get("id") for item in items]
    if not items or len(item_ids) != len(set(item_ids)):
        raise ValueError("Primary navigation must contain unique, non-empty items.")
    if navigation.get("active_item_id") not in item_ids:
        raise ValueError("Primary navigation active_item_id must match an item.")
    local_items = config.get("project_navigation", {}).get("items", [])
    local_ids = [item.get("id") for item in local_items]
    if not local_items or len(local_ids) != len(set(local_ids)):
        raise ValueError("Project navigation must contain unique, non-empty items.")
    if not config.get("site_name") or not config.get("site_url"):
        raise ValueError("Site name and canonical site URL are required.")
    return config

def write_json(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


KEYWORD_CHUNK_ORDER = [
    "C0_identity_invariant",
    "C1_reconstruction_environments",
    "C2_work_positioning",
    "C3_reconstruction_mechanics",
    "C4_semantic_connectome",
    "C5_failures_robustness",
    "C6_machine_readable_representation",
]


def load_keyword_surface_profiles(site_config):
    """Resolve the pinned canonical C0-C6 registry projection for public pages."""
    snapshot = read_json(DATA / "keyword_surface_profiles.json")
    source = snapshot.get("source", {})
    if snapshot.get("schema_version") != "1.0.0":
        raise ValueError("Unsupported keyword surface snapshot schema.")
    if source.get("registry_status") != "canonical-approved":
        raise ValueError("The pinned DIO/ODI keyword registry is not canonical-approved.")
    if source.get("registry_version") != "2.13.3":
        raise ValueError("Unexpected canonical keyword registry version.")
    if len(source.get("source_sha256", "")) != 64 or any(
        ch not in "0123456789abcdef" for ch in source.get("source_sha256", "")
    ):
        raise ValueError("The pinned canonical keyword registry SHA-256 is invalid.")
    if len(source.get("source_commit", "")) != 40:
        raise ValueError("The pinned canonical keyword registry commit is invalid.")

    profiles = snapshot.get("surface_profiles", {})
    if len(profiles) != 18:
        raise ValueError(f"Expected 16 methodology page keyword profiles; found {len(profiles)}.")
    chunks = snapshot.get("chunks", {})
    base_url = site_config["site_url"].rstrip("/")
    by_path, artifacts = {}, []
    used_page_keys, used_urls = set(), set()

    for profile_id, profile in profiles.items():
        if profile.get("status") != "canonical-approved" or profile.get("scope") != "derived-public-webpage":
            raise ValueError(f"{profile_id}: surface profile is not canonical-approved for a public webpage.")
        surface = profile.get("surface", {})
        if surface.get("repository") != "dan-beranek/dio-measurement-framework":
            raise ValueError(f"{profile_id}: profile is assigned to the wrong repository.")
        paths, urls = surface.get("paths"), surface.get("urls")
        if not isinstance(paths, list) or len(paths) != 1 or not isinstance(urls, list) or len(urls) != 1:
            raise ValueError(f"{profile_id}: exactly one page path and canonical URL are required.")
        path, page_url = paths[0], urls[0]
        if path == "index.html":
            expected_url = base_url + "/"
        elif isinstance(path, str) and path.endswith("/index.html"):
            expected_url = base_url + "/" + path[:-len("index.html")]
        else:
            raise ValueError(f"{profile_id}: page path must point to an index.html file.")
        if page_url != expected_url:
            raise ValueError(f"{profile_id}: path/URL binding mismatch: {path} -> {page_url}.")
        page_key = surface.get("page_key")
        if not page_key or page_key in used_page_keys or page_url in used_urls or path in by_path:
            raise ValueError(f"{profile_id}: duplicate or missing page identity.")
        used_page_keys.add(page_key)
        used_urls.add(page_url)

        selectors = profile.get("chunks", {})
        if set(selectors) != set(KEYWORD_CHUNK_ORDER):
            raise ValueError(f"{profile_id}: chunk selectors must exactly match C0-C6.")
        if selectors.get("C0_identity_invariant") != "all":
            raise ValueError(f"{profile_id}: C0 must be exported in full and first.")
        if not isinstance(selectors.get("C1_reconstruction_environments"), list):
            raise ValueError(f"{profile_id}: C1 must be an explicit ordered selection.")
        if selectors.get("C4_semantic_connectome") not in ("all", "none"):
            raise ValueError(f"{profile_id}: Semantic Connectome must be complete or absent.")

        resolved, resolved_chunks, seen = [], {}, set()
        for chunk_name in KEYWORD_CHUNK_ORDER:
            canonical_terms = chunks.get(chunk_name, {}).get("terms")
            if not isinstance(canonical_terms, list):
                raise ValueError(f"{profile_id}: canonical chunk {chunk_name} is missing.")
            selector = selectors[chunk_name]
            if selector == "all":
                selected = list(canonical_terms)
            elif selector == "none":
                selected = []
            elif isinstance(selector, list):
                selected = selector
                if chunk_name != "C2_work_positioning":
                    positions = [canonical_terms.index(term) if term in canonical_terms else -1 for term in selected]
                    if -1 in positions or positions != sorted(positions) or len(set(selected)) != len(selected):
                        raise ValueError(f"{profile_id}: {chunk_name} violates canonical term order or membership.")
                elif len({term.casefold() for term in selected}) != len(selected):
                    raise ValueError(f"{profile_id}: C2 contains duplicate terms.")
            else:
                raise ValueError(f"{profile_id}: invalid selector for {chunk_name}.")
            resolved_chunks[chunk_name] = selected
            for term in selected:
                folded = term.casefold()
                if folded not in seen:
                    seen.add(folded)
                    resolved.append(term)

        c0 = set(chunks["C0_identity_invariant"]["terms"])
        rationales = profile.get("term_rationales", {})
        required = set(resolved) - c0
        if set(rationales) != required or any(not str(rationales.get(term, "")).strip() for term in required):
            raise ValueError(f"{profile_id}: rationale coverage does not match the resolved keyword sequence.")
        if len(resolved) != len({term.casefold() for term in resolved}):
            raise ValueError(f"{profile_id}: resolved keyword sequence contains duplicates.")

        artifact = {
            "id": profile_id,
            "page_key": page_key,
            "path": path,
            "url": page_url,
            "purpose": profile.get("purpose", ""),
            "scope": profile.get("scope"),
            "keyword_chunks": resolved_chunks,
            "keywords": resolved,
            "keyword_rationales": rationales,
            "profile_status": profile.get("status"),
            "registry_version": source["registry_version"],
        }
        by_path[path] = {
            "profile_id": profile_id,
            "registry_version": source["registry_version"],
            "keywords": resolved,
        }
        artifacts.append(artifact)

    artifacts.sort(key=lambda item: item["url"])
    manifest = {
        "schema_version": "1.0.0",
        "site": {
            "id": base_url + "/#website",
            "url": base_url + "/",
            "name": site_config["site_name"],
            "repository": "dan-beranek/dio-measurement-framework",
        },
        "keyword_registry": source,
        "artifacts": artifacts,
    }
    return {"by_path": by_path, "manifest": manifest}

def md_list(items):
    return "\n".join(f"- {item}" for item in items) if items else "_Not specified._"

def md_legend(rows):
    if not rows:
        return "_No symbols are defined for this conceptual candidate._"
    lines = ["| Symbol | Meaning |", "|---|---|"]
    for row in rows:
        lines.append("| " + row["symbol"].replace("|", "\\|") + " | " + row["description"].replace("|", "\\|") + " |")
    return "\n".join(lines)

def load_and_validate(publication_id: str | None = None):
    framework = read_json(DATA / "framework.json")
    metrics = [read_json(path) for path in sorted((DATA / "metrics").glob("*.json"))]
    methods = read_json(DATA / "methods.json")["methods"]
    validate_czech_locales(framework, metrics, methods)
    references = read_json(DATA / "references.json")
    publication_registry = read_json(DATA / "publications.json")
    names = ("framework", "metric", "method", "references", "publication", "publications")
    schemas = {name: read_json(ROOT / "schemas" / (name + ".schema.json")) for name in names}
    for schema in schemas.values():
        Draft202012Validator.check_schema(schema)
    Draft202012Validator(schemas["framework"]).validate(framework)
    metric_validator = Draft202012Validator(schemas["metric"])
    for metric in metrics:
        metric_validator.validate(metric)
    method_validator = Draft202012Validator(schemas["method"])
    for method in methods:
        method_validator.validate(method)
    Draft202012Validator(schemas["references"]).validate(references)
    Draft202012Validator(schemas["publications"]).validate(publication_registry)
    publication_records = load_publication_records(
        DATA, publication_registry, schemas["publication"]
    )
    for record in publication_records:
        full_text = record["manifest"].get("full_text")
        if full_text:
            source_path = (ROOT / full_text["source"]).resolve()
            if not source_path.is_relative_to(ROOT) or not source_path.is_file():
                raise ValueError(
                    f"Full-text manuscript source is missing or outside the repository: {full_text['source']}"
                )
    if publication_id:
        selected_records = [
            item for item in publication_records
            if str(item["manifest"].get("id")) == publication_id
        ]
        if len(selected_records) != 1:
            available = [str(item["manifest"].get("id")) for item in publication_records]
            raise ValueError(
                f"Publication id {publication_id!r} must resolve to exactly one registered record; "
                f"available ids: {available}."
            )
        publication = selected_records[0]["manifest"]
    else:
        publication = next(item["manifest"] for item in publication_records if item["primary"])

    metric_ids = [item["id"] for item in metrics]
    method_ids = [item["id"] for item in methods]
    if len(metric_ids) != len(set(metric_ids)):
        raise ValueError("Duplicate metric identifiers.")
    if len(method_ids) != len(set(method_ids)):
        raise ValueError("Duplicate method identifiers.")
    known_metrics, known_methods = set(metric_ids), set(method_ids)
    known_layers = {item["id"] for item in framework["identity_layers"]}
    for metric in metrics:
        if set(metric["methods"]) - known_methods:
            raise ValueError("Unknown method reference in " + metric["id"])
        if set(metric["related_metrics"]) - known_metrics:
            raise ValueError("Unknown related metric in " + metric["id"])
        if set(metric["layers"]) - known_layers:
            raise ValueError("Unknown identity layer in " + metric["id"])
    for method in methods:
        if set(method["used_by"]) - known_metrics:
            raise ValueError("Unknown metric in method " + method["id"])
    metrics.sort(key=lambda item: item["order"])
    methods.sort(key=lambda item: item["name"].casefold())
    return framework, metrics, methods, references, publication, publication_records, publication_registry

def equation_markdown(metric):
    latex = metric["equation"].get("latex")
    return "$$\n" + latex + "\n$$" if latex else "_" + metric["equation"]["plain"] + "_"

def metric_markdown(metric, metric_by_id, method_by_id):
    related = [f"[{item} — {metric_by_id[item]['name']}](./{metric_by_id[item]['slug']}.md)" for item in metric["related_metrics"]]
    methods = [method_by_id[item]["name"] for item in metric["methods"]]
    return "\n".join([
        f"# {metric['id']} — {metric['name']}", "",
        f"**Area:** {metric['area']}  ", f"**Status:** {STATUS[metric['status']]}  ", "**Specification version:** 0.1.0", "",
        metric["summary"], "", "## What it observes", "", metric["phenomenon"], "",
        "## Research questions", "", md_list(metric["research_questions"]), "",
        "## Equation", "", equation_markdown(metric), "", metric["equation"]["plain"], "",
        "### Equation legend", "", md_legend(metric["equation"]["legend"]), "",
        "### Equation notes", "", md_list(metric["equation"]["notes"]), "",
        "## Inputs", "", md_list(metric["inputs"]), "",
        "## Calculation procedure", "",
        "\n".join(f"{index}. {item}" for index, item in enumerate(metric["calculation"], 1)), "",
        "## Outputs to preserve", "", md_list(metric["outputs"]), "",
        "## Interpretation", "", "**May indicate:**", "", metric["interpretation"]["may_indicate"], "",
        "**Must not be taken to establish:**", "", metric["interpretation"]["must_not_establish"], "",
        "## Broader context", "", metric["context"], "",
        "**Identity layers:** " + ", ".join(metric["layers"]), "",
        "## Relationships to other metrics and methods", "",
        "**Related metrics:** " + (", ".join(related) if related else "None specified."), "",
        "**Methods:** " + (", ".join(methods) if methods else "None specified."), "",
        "### Cross-metric research questions", "", md_list(metric["cross_metric_questions"]), "",
        "## Open specification questions", "", md_list(metric["open_questions"]), "",
        "---", "", "[Return to the metric catalogue](./catalog.md)", ""
    ])

def render_catalog(metrics):
    rows = ["# DIO-MF Metric Catalogue", "",
            "Generated from the canonical JSON records in data/metrics/. Status describes specification maturity, not relative quality.",
            "", "| ID | Metric | Area | Status |", "|---|---|---|---|"]
    for metric in metrics:
        rows.append(f"| [{metric['id']}](./{metric['slug']}.md) | [{metric['name']}](./{metric['slug']}.md) | {metric['area']} | {STATUS[metric['status']]} |")
    rows += ["", f"Catalogue size: {len(metrics)} initial metric specifications.", "",
             "A metric is distinct from the mathematical or computational method used to calculate it. See the methods catalogue.", ""]
    return "\n".join(rows)

def render_methods(methods, metric_by_id):
    parts = ["# DIO-MF Mathematical and Computational Methods", "",
             "Generated from data/methods.json. Methods are procedures, not DIO-MF metrics.", ""]
    for method in methods:
        links = [f"[{item} — {metric_by_id[item]['name']}](../metrics/{metric_by_id[item]['slug']}.md)" for item in method["used_by"]]
        parts += [f"## {method['name']}", "", f"ID: {method['id']} · Category: {method['category']}", "", method["description"], ""]
        if method.get("formula"):
            parts += ["$$", method["formula"], "$$", ""]
        parts += ["Used by: " + ", ".join(links), "", "Methodological considerations:", md_list(method["considerations"]), ""]
    return "\n".join(parts)

def render_architecture(framework):
    parts = [
        f"# {framework['title']} — Architecture", "",
        f"Version: {framework['version']} · Status: {framework['status'].replace('_', ' ').title()}", "",
        "## Methodological Principle", "",
        f"> **{framework['principle']['cs']}**", "",
        f"> {framework['principle']['en']}", "", framework["abstract"], "",
        "## Foundational commitments", "", md_list(framework["commitments"]), "",
        "## Research orientations", ""
    ]
    for item in framework["research_orientations"]:
        parts += [f"### {item['title']}", "", item["description"], ""]
    parts += ["## Identity representation layers", ""]
    for item in framework["identity_layers"]:
        parts += [f"### {item['title']}", "", item["description"], ""]
    for item in framework["paper_sections"]:
        parts += [f"## {item['title']}", "", item["body"], ""]
    return "\n".join(parts)

def render_readme(framework, metrics):
    lines = [
        f"# {framework['title']} ({framework['acronym']})", "",
        f"**{framework['subtitle']}**", "",
        "## Methodological principle", "",
        f"> **{framework['principle']['cs']}**", "", f"> {framework['principle']['en']}", "",
        framework["abstract"], "", "## Explore the methodology", "",
        "- Metric catalogue: individual metric specifications, equations, legends, interpretation, context, and open questions.",
        "- Methods catalogue: mathematical and computational methods, distinct from metrics.",
        "- Methodology architecture: research orientation, identity layers, and analytical structure.",
        "- Canonical JSON source: data/framework.json, data/metrics/, data/methods.json, data/publications.json, and the publication manifests it references.",
        "- Publications: versioned web-first preprints generated from canonical source data; PDF is an optional export. See docs/publishing.md.",
        "- Rights and licensing review: docs/rights-and-licensing.md — an explicit, scope-bound checkpoint before publication.", "",
        "## Metric inventory", "", "| ID | Metric | Status |", "|---|---|---|"
    ]
    for metric in metrics:
        lines.append(f"| {metric['id']} | {metric['name']} | {STATUS[metric['status']]} |")
    lines += [
        "", "## One source, multiple outputs", "",
        "Canonical JSON records are validated against JSON Schema. The build pipeline generates repository-facing Markdown, a methodological paper draft, consolidated JSON exports, a Publications catalogue, and versioned web-preprint previews. Released web preprints are published as HTML; PDF remains an optional manual export, and Zenodo deposits remain a separate publication step.", "",
        "Run locally: python -m pip install -r requirements.txt && python scripts/build.py", "",
        "Build outputs are written to build/.", "", "## DIO/ODI research corpus", "",
        "- " + framework["relations"][1]["url"],
        "- " + framework["relations"][0]["url"],
        "- https://doi.org/" + framework["relations"][0]["doi"],
        "- https://orcid.org/" + framework["author"]["orcid"], ""
    ]
    return "\n".join(lines)

def render_paper(framework, metrics, methods, references, publication):
    parts = [
        f"# {framework['title']}", "", f"## {framework['subtitle']}", "",
        f"**Author:** {framework['author']['name']}  ",
        f"**ORCID:** https://orcid.org/{framework['author']['orcid']}  ",
        f"**Version:** {publication['version']}  ", "**Document status:** Methodological preprint draft", "",
        "## Methodological Principle", "", f"> **{framework['principle']['cs']}**", "",
        f"> {framework['principle']['en']}", "",
        "DIO-MF is not a single-index model. It is a multi-metric measurement and analytical methodology in which metric configurations and relationships across metric outputs constitute primary objects of observation and research.", "",
        "## Abstract", "", framework["abstract"], "", "## Scope and research orientation", ""
    ]
    for item in framework["research_orientations"]:
        parts += [f"### {item['title']}", "", item["description"], ""]
    parts += ["## Foundational commitments", "", md_list(framework["commitments"]), "", "## Identity representation layers", ""]
    for layer in framework["identity_layers"]:
        parts += [f"### {layer['title']}", "", layer["description"], ""]
    for section in framework["paper_sections"]:
        parts += [f"## {section['title']}", "", section["body"], ""]
        if section["id"] == "measurement-object":
            parts += [
                "### Core measurement objects", "", "| Object | Role in the methodology |", "|---|---|",
                "| Entity | The referent whose identity is being studied. |",
                "| Representation | A source-dependent expression or portrayal of an entity. |",
                "| Identity element | An identifiable claim, attribute, name, description, role, or identifier. |",
                "| Relation | A typed connection among entities, representations, sources, or identity elements. |",
                "| Source | The origin from which evidence is obtained. |",
                "| Observation | A time- and context-bounded measurement event. |", ""
            ]
        if section["id"] == "metric-observation":
            parts += ["## Initial metric catalogue", "",
                      "The catalogue is provisional. Inclusion means that a metric is a candidate for specification and study; it does not imply empirical validation.", ""]
            for metric in metrics:
                parts += [
                    f"### {metric['id']} — {metric['name']}", "",
                    f"**Area:** {metric['area']} · **Status:** {STATUS[metric['status']]}", "",
                    metric["summary"], "", f"**What it observes:** {metric['phenomenon']}", "",
                    "#### Candidate equation", "", equation_markdown(metric), "", metric["equation"]["plain"], "",
                    "#### Equation legend", "", md_legend(metric["equation"]["legend"]), "",
                    "#### Equation notes", "", md_list(metric["equation"]["notes"]), "",
                    "#### Inputs", "", md_list(metric["inputs"]), "",
                    "#### Calculation", "",
                    "\n".join(f"{i}. {item}" for i, item in enumerate(metric["calculation"], 1)), "",
                    "#### Outputs to preserve", "", md_list(metric["outputs"]), "",
                    "#### Interpretation", "",
                    "**May indicate:** " + metric["interpretation"]["may_indicate"], "",
                    "**Must not establish:** " + metric["interpretation"]["must_not_establish"], "",
                    "#### Broader context", "", metric["context"], "",
                    "#### Cross-metric research questions", "", md_list(metric["cross_metric_questions"]), "",
                    "#### Open specification questions", "", md_list(metric["open_questions"]), ""
                ]
    parts += ["## Mathematical and computational methods", "",
              "A method is a mathematical or computational procedure used within a metric. A method is not itself a DIO-MF metric, and may support more than one metric.", ""]
    for method in methods:
        parts += [f"### {method['name']}", "", method["description"], "",
                  "Used by: " + ", ".join(method["used_by"]), ""]
        if method.get("formula"):
            parts += ["$$", method["formula"], "$$", ""]
        parts += ["Methodological considerations:", md_list(method["considerations"]), ""]
    parts += ["## References and related DIO/ODI works", "",
              "The initial reference registry records the DIO/ODI research-corpus relationship. Individual metric constructs and calculation methods require targeted literature review before this draft is treated as a literature-grounded or empirically validated methodology.", ""]
    for reference in references:
        doi = " https://doi.org/" + reference["doi"] if reference.get("doi") else ""
        parts.append(f"- {reference['authors'][0]} ({reference['year']}). *{reference['title']}*. {reference['url']}.{doi}")
    parts += ["", "## Development status and next research steps", "",
              "This initial version establishes the data model, methodological architecture, and provisional metric/method inventories. It does not claim that all listed metrics are operationally specified or empirically validated.", "",
              "The next stages are to complete metric-specific operational contracts, review the literature supporting each construct and calculation method, define evaluation datasets and ground truth where applicable, test repeatability, and record comparability conditions. Results should continue to preserve metric configurations and cross-metric patterns rather than collapsing them into a single index.", ""]
    return "\n".join(parts)

def render_page_hero(kicker, title, lead):
    """Render the shared catalogue/publication hero component."""
    return (
        '<section class="page-hero">'
        f'<p class="page-hero-kicker">{html.escape(kicker)}</p>'
        f'<h1>{html.escape(title)}</h1>'
        f'<p class="page-hero-lead">{html.escape(lead)}</p>'
        '</section>'
    )


def render_primary_navigation(site_config, canonical_path="/"):
    navigation = site_config["primary_navigation"]
    active_id = navigation["active_item_id"]
    source_site_url = navigation["source_site_url"]
    links = []
    for item in navigation["items"]:
        # Navigation paths belong to the source site (Vocab), not this
        # deployment (Method). urljoin preserves absolute external URLs.
        href = urljoin(source_site_url, item["href"])
        attrs = [f'href="{html.escape(href, quote=True)}"']
        if item["id"] == active_id:
            current = "page" if canonical_path == "/" else "location"
            attrs.append(f'aria-current="{current}"')
        if item.get("target") == "_blank":
            attrs.extend(['target="_blank"', 'rel="noopener noreferrer"'])
        links.append(f'<a {" ".join(attrs)}>{html.escape(item["label"])}</a>')
    return '<nav class="site-nav" aria-label="Primary navigation">' + "".join(links) + "</nav>"


def render_math_equation(latex):
    """Wrap TeX in a MathJax display block without exposing raw HTML delimiters."""
    escaped_latex = html.escape(latex, quote=False)
    return f'<div class="equation">\\[{escaped_latex}\\]</div>'


def render_project_navigation(site_config, base, active_page):
    links = []
    for item in site_config["project_navigation"]["items"]:
        href = item["href"]
        if not item.get("external") and not urlparse(href).scheme:
            href = f'{base.rstrip("/")}/{href}'
        attrs = [f'href="{html.escape(href, quote=True)}"']
        if item["id"] == active_page:
            attrs.append('aria-current="page"')
        if item.get("external"):
            attrs.extend(['target="_blank"', 'rel="noopener noreferrer"'])
        links.append(f'<a {" ".join(attrs)}>{html.escape(item["label"])}</a>')
    return '<nav class="project-nav" aria-label="DIO methodology navigation">' + "".join(links) + "</nav>"


def render_language_switch(site_url, route, current_lang):
    """Render a visible EN/CZ switch for the equivalent route in the other language."""
    if current_lang not in {"en", "cs"}:
        raise ValueError("Language switch supports only 'en' and 'cs'.")
    route = "/" + route.lstrip("/")
    base_url = site_url.rstrip("/")
    en_url = base_url + route
    cs_url = base_url + "/cs" + route
    aria_label = "Language" if current_lang == "en" else "Jazyk"
    en_current = ' aria-current="page"' if current_lang == "en" else ""
    cs_current = ' aria-current="page"' if current_lang == "cs" else ""
    return (
        f'<nav class="language-switch" aria-label="{aria_label}">'
        f'<a href="{html.escape(en_url, quote=True)}" hreflang="en" lang="en"{en_current}>EN</a>'
        f'<a href="{html.escape(cs_url, quote=True)}" hreflang="cs" lang="cs"{cs_current}>CZ</a>'
        '</nav>'
    )


def inject_language_switch(document, site_url, route, current_lang):
    """Insert the language switch inside the global header exactly once."""
    if 'class="language-switch"' in document:
        return document
    if "</header>" not in document:
        raise ValueError("Cannot insert the language switch: page header is missing.")
    switch = render_language_switch(site_url, route, current_lang)
    return document.replace("</header>", switch + "</header>", 1)


def add_paired_language_switches(english_pages, czech_pages, site_url):
    """Add reciprocal visible switches and hreflang metadata to matched routes."""
    base_url = site_url.rstrip("/")
    for english_path in list(english_pages):
        if not english_path.endswith(".html"):
            continue
        czech_path = "cs/" + english_path
        if czech_path not in czech_pages:
            continue
        route = "/" if english_path == "index.html" else "/" + english_path[:-len("index.html")]
        en_url = base_url + route
        cs_url = base_url + "/cs" + route
        alternate = (
            f'<link rel="alternate" hreflang="en" href="{html.escape(en_url, quote=True)}">'
            f'<link rel="alternate" hreflang="cs" href="{html.escape(cs_url, quote=True)}">'
        )
        english_pages[english_path] = inject_language_switch(
            english_pages[english_path], base_url, route, "en"
        )
        czech_pages[czech_path] = inject_language_switch(
            czech_pages[czech_path], base_url, route, "cs"
        )
        if 'hreflang="cs"' not in english_pages[english_path]:
            english_pages[english_path] = english_pages[english_path].replace("</head>", alternate + "</head>")
    return english_pages, czech_pages


def html_page(title, body, site_config, active_page, canonical_path, base=".", description=None, head_extra="", body_class="page--home", keyword_metadata=None, lang="en"):
    canonical_url = html.escape(site_config["site_url"].rstrip("/") + canonical_path, quote=True)
    page_description = html.escape(
        description or "DIO Measurement Methodology: digital identity metrics, measurement constructs, computational methods, and cross-metric pattern analysis.",
        quote=True,
    )
    route_path = canonical_path[3:] if canonical_path.startswith("/cs/") else canonical_path
    page_type = (
        "ScholarlyArticle" if route_path.startswith("/publications/") else
        "TechArticle" if route_path.startswith("/metrics/") and route_path != "/metrics/" else
        "CollectionPage" if route_path in ("/metrics/", "/methods/", "/publications/") else
        "WebPage"
    )
    metadata_head = render_head(site_config, title, description, canonical_path, page_type, keyword_metadata=keyword_metadata, lang=lang)
    primary_navigation = render_primary_navigation(site_config, canonical_path)
    project_navigation = render_project_navigation(site_config, base, active_page)
    if lang == "cs":
        primary_navigation = primary_navigation.replace('aria-label="Primary navigation"', 'aria-label="Hlavní navigace"')
        project_navigation = project_navigation.replace('aria-label="DIO methodology navigation"', 'aria-label="Navigace metodiky DIO"')
    footer_label = "Výzkumný korpus DIO/ODI" if lang == "cs" else "DIO/ODI research corpus"
    document_brand = site_config["site_name"] if lang == "cs" else "DIO Methodology"
    footer_brand = site_config["site_name"] if lang == "cs" else site_config["site_name"] + " · Measurement methodology"
    return f"""<!doctype html>
<html lang="{html.escape(lang, quote=True)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{page_description}">
<meta name="theme-color" content="#111113">
<title>{html.escape(title)} | {html.escape(document_brand)}</title><link rel="canonical" href="{canonical_url}"><link rel="stylesheet" href="{base}/assets/site.css?v={CSS_VERSION}">
{metadata_head}
{head_extra}
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script></head>
<body class="page {html.escape(body_class, quote=True)}">
<header class="mf-header">{primary_navigation}{project_navigation}</header>
<main class="portal-main mf-main">{body}</main>
<footer class="portal-footer mf-footer"><span>{html.escape(footer_brand)}</span><a href="https://danielberanek.cz/manifest-dio/">{footer_label}</a></footer>
</body></html>"""


def render_method_catalog_jsonld(methods, site_url, lang="en"):
    """Expose each method as a stable, individually addressable DefinedTerm."""
    base = site_url.rstrip("/") + "/methods/"
    catalog_uri = base + "#method-catalogue"
    graph = [{
        "@type": "DefinedTermSet",
        "@id": catalog_uri,
        "url": base,
        "name": "Matematické a výpočetní metody" if lang == "cs" else "Mathematical and Computational Methods",
        "inLanguage": lang,
        "hasDefinedTerm": [],
    }]
    seen = set()
    for method in methods:
        method_id = method.get("id", "")
        if not method_id or not all(ch.islower() or ch.isdigit() or ch == "-" for ch in method_id):
            raise ValueError(f"Invalid stable DIO-MF method identifier: {method_id!r}")
        if method_id in seen:
            raise ValueError(f"Duplicate DIO-MF method identifier: {method_id!r}")
        seen.add(method_id)
        uri = base + "#method-" + method_id
        graph.append({
            "@type": "DefinedTerm",
            "@id": uri,
            "url": uri,
            "name": method["name"],
            "description": method["description"],
            "termCode": method_id,
            "inLanguage": lang,
            "inDefinedTermSet": {"@id": catalog_uri},
        })
        graph[0]["hasDefinedTerm"].append({"@id": uri})
    payload = json.dumps(
        {"@context": "https://schema.org", "@graph": graph},
        ensure_ascii=False,
        separators=(",", ":"),
    ).replace("</", "<\\/")
    return '<script type="application/ld+json" data-dio-mf-method-identifiers="true">' + payload + "</script>"


CSS = (ROOT / "site" / "site.css").read_text(encoding="utf-8")
CSS_VERSION = hashlib.sha256(CSS.encode("utf-8")).hexdigest()[:12]


def render_site(framework, metrics, methods, site_config, publication_registry, publication_records, keyword_profiles=None):
    output = {}
    keyword_profiles = keyword_profiles or load_keyword_surface_profiles(site_config)
    page_profiles = keyword_profiles["by_path"]
    cards, rows = [], []
    for metric in metrics:
        cards.append(f'<a class="metric-card" href="metrics/{metric["slug"]}/"><span class="metric-id">{html.escape(metric["id"])}</span><span class="status">{html.escape(STATUS[metric["status"]])}</span><h3>{html.escape(metric["name"])}</h3><p>{html.escape(metric["summary"])}</p><small>{html.escape(metric["area"])}</small></a>')
        rows.append(f'<a class="metric-row" href="{metric["slug"]}/"><span class="metric-id">{html.escape(metric["id"])}</span><span class="metric-name"><strong>{html.escape(metric["name"])}</strong><small>{html.escape(metric["area"])}</small></span><span class="status">{html.escape(STATUS[metric["status"]])}</span></a>')
    hero = f'<section class="page-hero"><p class="page-hero-kicker">Digital Identity Optimization / Ontology of Digital Identity</p><h1>{html.escape(framework["title"])}</h1><p class="page-hero-lead">{html.escape(framework["subtitle"])}</p><div class="mf-principle"><p class="eyebrow">Methodological principle</p><p>{html.escape(framework["principle"]["en"])}</p></div><p class="lead">{html.escape(framework["abstract"])}</p><p><a href="metrics/">Explore metrics →</a></p></section>'
    orientations = "".join(f'<section><p class="eyebrow">{html.escape(item["title"])}</p><p>{html.escape(item["description"])}</p></section>' for item in framework["research_orientations"])
    layers = "".join(f'<article><h3>{html.escape(item["title"])}</h3><p>{html.escape(item["description"])}</p></article>' for item in framework["identity_layers"])
    body = hero + f'<section><h2>Complementary observations, not one index</h2><p>{len(metrics)} initial metric specifications</p><div class="mf-grid">{"".join(cards)}</div></section><div class="mf-two-col">{orientations}</div><section><h2>Identity representation layers</h2><div class="mf-layer-grid">{layers}</div></section><section class="mf-note"><h2>Specification maturity</h2><p>Catalogue inclusion does not imply empirical validation. Each metric records its own status, inputs, calculation approach, interpretation boundaries, and open questions.</p></section>'
    output["index.html"] = html_page(framework["title"], body, site_config, "overview", "/", description="DIO Measurement Methodology: digital identity metrics, semantic alignment, entity disambiguation, graph structure, retrieval quality, and cross-metric analysis.", keyword_metadata=page_profiles["index.html"])
    metrics_body = (
        render_page_hero(
            "Metric architecture",
            "Metric catalogue",
            "Complementary metrics for observing different properties of digital identity representations and analysing derived metric configurations. Status indicates specification maturity, not relative quality.",
        )
        + '<div class="metric-list" aria-label="Metric specifications">' + "".join(rows) + "</div>"
    )
    output["metrics/index.html"] = html_page(
        "Digital Identity Metrics", metrics_body, site_config, "metrics", "/metrics/", "..", description=f"{len(metrics)} DIO measurement metrics covering semantic alignment, disambiguation, graph structure, retrieval quality, invariance, and cross-layer consistency.", keyword_metadata=page_profiles["metrics/index.html"]
    )
    for metric in metrics:
        latex = metric["equation"].get("latex")
        eq_html = render_math_equation(latex) if latex else f'<p class="note">{html.escape(metric["equation"]["plain"])}</p>'
        legend = "".join(f'<tr><td><code>{html.escape(item["symbol"])}</code></td><td>{html.escape(item["description"])}</td></tr>' for item in metric["equation"]["legend"])
        body = (
            f'<p class="eyebrow"><a href="../">Metrics</a> / {html.escape(metric["id"])}</p><div class="metric-heading"><span class="metric-id">{html.escape(metric["id"])}</span><div><h1>{html.escape(metric["name"])}</h1><p class="subtitle">{html.escape(metric["area"])} · {html.escape(STATUS[metric["status"]])}</p></div></div>'
            f'<p class="lead">{html.escape(metric["summary"])}</p><section><h2>What it observes</h2><p>{html.escape(metric["phenomenon"])}</p></section>'
            f'<section><h2>Equation</h2>{eq_html}<p>{html.escape(metric["equation"]["plain"])}</p><h3>Equation legend</h3><div class="table-wrap equation-legend-wrap" role="region" aria-label="Equation legend"><table class="equation-legend"><thead><tr><th scope="col">Symbol</th><th scope="col">Meaning</th></tr></thead><tbody>{legend}</tbody></table></div><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["equation"]["notes"])}</ul></section>'
            f'<section><h2>Inputs</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["inputs"])}</ul></section>'
            f'<section><h2>Calculation procedure</h2><ol>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["calculation"])}</ol></section>'
            f'<section><h2>Outputs to preserve</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["outputs"])}</ul></section>'
            f'<section><h2>Interpretation</h2><p><strong>May indicate:</strong> {html.escape(metric["interpretation"]["may_indicate"])}</p><p><strong>Must not establish:</strong> {html.escape(metric["interpretation"]["must_not_establish"])}</p></section>'
            f'<section><h2>Broader context</h2><p>{html.escape(metric["context"])}</p></section>'
            f'<section><h2>Related metrics and methods</h2><p><strong>Metrics:</strong> {html.escape(", ".join(metric["related_metrics"]))}</p><p><strong>Methods:</strong> {html.escape(", ".join(metric["methods"]))}</p><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["cross_metric_questions"])}</ul></section>'
            f'<section><h2>Open specification questions</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["open_questions"])}</ul></section>'
        )
        output[f"metrics/{metric['slug']}/index.html"] = html_page(f"{metric['name']} ({metric['id']})", body, site_config, "metrics", f"/metrics/{metric['slug']}/", "../..", description=(f"{metric['name']}: {metric['summary']}")[:160].rsplit(" ", 1)[0], keyword_metadata=page_profiles[f"metrics/{metric['slug']}/index.html"])
    method_sections = []
    for method in methods:
        formula = render_math_equation(method["formula"]) if method.get("formula") else ""
        method_sections.append(f'<section id="method-{html.escape(method["id"], quote=True)}"><h2>{html.escape(method["name"])}</h2><p class="eyebrow">{html.escape(method["category"])}</p><p>{html.escape(method["description"])}</p>{formula}<p><strong>Used by:</strong> {html.escape(", ".join(method["used_by"]))}</p><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in method["considerations"])}</ul></section>')
    methods_body = (
        render_page_hero(
            "Calculation layer",
            "Mathematical and computational methods",
            "Methods are not metrics. One method may support several metrics, and one metric may combine several methods.",
        )
        + '<div id="method-catalogue">' + "".join(method_sections) + "</div>"
    )
    output["methods/index.html"] = html_page(
        "Mathematical and Computational Methods", methods_body, site_config, "methods", "/methods/", "..", description="Mathematical, statistical, information-theoretic, vector, graph, and retrieval methods used to calculate and interpret DIO digital identity metrics.", keyword_metadata=page_profiles["methods/index.html"], head_extra=render_method_catalog_jsonld(methods, site_config["site_url"], "en")
    )
    publications_body = render_publications_index_content(publication_registry, publication_records)
    output["publications/index.html"] = html_page(
        publication_registry["title"],
        publications_body,
        site_config,
        "publications",
        "/publications/",
        "..",
        description=publication_registry["description"],
        body_class="page--publications",
        keyword_metadata=page_profiles["publications/index.html"],
    )
    output["assets/site.css"] = CSS
    return output


STATUS_CS = {
    "candidate": "Kandidátní",
    "operationalization_required": "Vyžaduje operacionalizaci",
    "experimental": "Experimentální",
    "operational": "Operativní",
    "validated_for_declared_scope": "Validováno pro deklarovaný rozsah",
}

def render_czech_site(framework, metrics, methods, site_config):
    """Render only pages with complete Czech source data; never fall back to English copy."""
    config = json.loads(json.dumps(site_config))
    config["site_name"] = "Metodika měření DIO"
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
    for item in config["primary_navigation"]["items"]:
        item["label"] = primary_labels.get(item["id"], item["label"])
    config["project_navigation"]["items"] = [
        {"id": "overview", "label": "Přehled", "href": config["site_url"].rstrip("/") + "/cs/"},
        {"id": "metrics", "label": "Metriky", "href": config["site_url"].rstrip("/") + "/cs/metrics/"},
        {"id": "methods", "label": "Metody", "href": config["site_url"].rstrip("/") + "/cs/methods/"},
        {"id": "repository", "label": "GitHub", "href": "https://github.com/dan-beranek/dio-measurement-framework", "external": False},
    ]
    site_url = config["site_url"].rstrip("/")
    layer_names = {"structural": "Strukturální", "narrative": "Narativní", "relational": "Vztahová"}
    method_by_id = {item["id"]: item for item in methods}
    metric_by_id = {item["id"]: item for item in metrics}
    output = {}

    def alternates(path):
        en = site_url + path
        cs = site_url + "/cs" + path
        return (
            f'<link rel="alternate" hreflang="en" href="{html.escape(en, quote=True)}">'
            f'<link rel="alternate" hreflang="cs" href="{html.escape(cs, quote=True)}">'
        )

    cards = []
    for metric in metrics:
        cards.append(
            f'<a class="metric-card" href="metrics/{metric["slug"]}/">'
            f'<span class="metric-id">{html.escape(metric["id"])}</span>'
            f'<span class="status">{html.escape(STATUS_CS[metric["status"]])}</span>'
            f'<h3>{html.escape(metric["name"])}</h3><p>{html.escape(metric["summary"])}</p>'
            f'<small>{html.escape(metric["area"])}</small></a>'
        )
    orientations = "".join(
        f'<section><p class="eyebrow">{html.escape(item["title"])}</p><p>{html.escape(item["description"])}</p></section>'
        for item in framework["research_orientations"]
    )
    layers = "".join(
        f'<article><h3>{html.escape(item["title"])}</h3><p>{html.escape(item["description"])}</p></article>'
        for item in framework["identity_layers"]
    )
    home_body = (
        f'<section class="page-hero"><p class="page-hero-kicker">Digital Identity Optimization / Ontology of Digital Identity</p>'
        f'<h1>{html.escape(framework["title"])}</h1><p class="page-hero-lead">{html.escape(framework["subtitle"])}</p>'
        f'<div class="mf-principle"><p class="eyebrow">Metodický princip</p><p>{html.escape(framework["principle"])}</p></div>'
        f'<p class="lead">{html.escape(framework["abstract"])}</p><p><a href="metrics/">Prozkoumat metriky →</a></p></section>'
        + f'<section><h2>Komplementární pozorování, nikoli jeden index</h2><p>{len(metrics)} specifikací metrik</p><div class="mf-grid">{"".join(cards)}</div></section>'
        + f'<div class="mf-two-col">{orientations}</div><section><h2>Vrstvy reprezentace identity</h2><div class="mf-layer-grid">{layers}</div></section>'
        + '<section class="mf-note"><h2>Zralost specifikací</h2><p>Zařazení do katalogu neznamená empirickou validaci. Každá metrika uvádí vlastní stav, vstupy, postup výpočtu, hranice interpretace a otevřené otázky.</p></section>'
    )
    output["cs/index.html"] = html_page(
        framework["title"], home_body, config, "overview", "/cs/", "..",
        description=framework["abstract"], head_extra=alternates("/"), lang="cs"
    )

    rows = []
    for metric in metrics:
        rows.append(
            f'<a class="metric-row" href="{metric["slug"]}/"><span class="metric-id">{html.escape(metric["id"])}</span>'
            f'<span class="metric-name"><strong>{html.escape(metric["name"])}</strong><small>{html.escape(metric["area"])}</small></span>'
            f'<span class="status">{html.escape(STATUS_CS[metric["status"]])}</span></a>'
        )
    catalogue_body = (
        '<section class="page-hero"><p class="page-hero-kicker">Architektura metrik</p><h1>Katalog metrik</h1>'
        '<p class="page-hero-lead">Komplementární metriky pro pozorování různých vlastností reprezentací digitální identity a analýzu konfigurací jejich výstupů. Stav vyjadřuje zralost specifikace, nikoli relativní kvalitu.</p></section>'
        + '<div class="metric-list" aria-label="Specifikace metrik">' + "".join(rows) + "</div>"
    )
    output["cs/metrics/index.html"] = html_page(
        "Metriky digitální identity", catalogue_body, config, "metrics", "/cs/metrics/", "../..",
        description="Český katalog dvanácti metrických specifikací metodiky DIO-MF.", head_extra=alternates("/metrics/"), lang="cs"
    )

    for metric in metrics:
        latex = metric["equation"].get("latex")
        eq_html = render_math_equation(latex) if latex else f'<p class="note">{html.escape(metric["equation"]["plain"])}</p>'
        legend = "".join(
            f'<tr><td><code>{html.escape(item["symbol"])}</code></td><td>{html.escape(item["description"])}</td></tr>'
            for item in metric["equation"]["legend"]
        )
        related = "".join(
            f'<li><a href="../{html.escape(metric_by_id[item]["slug"], quote=True)}/">{html.escape(item)} — {html.escape(metric_by_id[item]["name"])}</a></li>'
            for item in metric["related_metrics"]
        )
        method_names = ", ".join(method_by_id[item]["name"] for item in metric["methods"])
        layer_names_text = ", ".join(layer_names[item] for item in metric["layers"])
        body = (
            f'<p class="eyebrow"><a href="../">Metriky</a> / {html.escape(metric["id"])}</p>'
            + f'<div class="metric-heading"><span class="metric-id">{html.escape(metric["id"])}</span><div><h1>{html.escape(metric["name"])}</h1>'
            + f'<p class="subtitle">{html.escape(metric["area"])} · {html.escape(STATUS_CS[metric["status"]])}</p></div></div>'
            + f'<p class="lead">{html.escape(metric["summary"])}</p><section><h2>Co pozoruje</h2><p>{html.escape(metric["phenomenon"])}</p></section>'
            + f'<section><h2>Výzkumné otázky</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["research_questions"])}</ul></section>'
            + f'<section><h2>Rovnice</h2>{eq_html}<p>{html.escape(metric["equation"]["plain"])}</p><h3>Legenda rovnice</h3>'
            + f'<div class="table-wrap equation-legend-wrap" role="region" aria-label="Legenda rovnice"><table class="equation-legend"><thead><tr><th scope="col">Symbol</th><th scope="col">Význam</th></tr></thead><tbody>{legend}</tbody></table></div>'
            + f'<h3>Poznámky k rovnici</h3><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["equation"]["notes"])}</ul></section>'
            + f'<section><h2>Vstupy</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["inputs"])}</ul></section>'
            + f'<section><h2>Postup výpočtu</h2><ol>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["calculation"])}</ol></section>'
            + f'<section><h2>Výstupy, které je třeba zachovat</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["outputs"])}</ul></section>'
            + f'<section><h2>Interpretace</h2><p><strong>Může indikovat:</strong> {html.escape(metric["interpretation"]["may_indicate"])}</p>'
            + f'<p><strong>Nesmí být považováno za důkaz:</strong> {html.escape(metric["interpretation"]["must_not_establish"])}</p></section>'
            + f'<section><h2>Širší kontext</h2><p>{html.escape(metric["context"])}</p></section>'
            + f'<section><h2>Vztahy k dalším metrikám a metodám</h2><p><strong>Vrstvy identity:</strong> {html.escape(layer_names_text)}</p>'
            + f'<p><strong>Metody:</strong> {html.escape(method_names)}</p><ul>{related}</ul>'
            + f'<h3>Výzkumné otázky napříč metrikami</h3><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["cross_metric_questions"])}</ul></section>'
            + f'<section><h2>Otevřené otázky specifikace</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["open_questions"])}</ul></section>'
        )
        route = "/cs/metrics/" + metric["slug"] + "/"
        output["cs/metrics/" + metric["slug"] + "/index.html"] = html_page(
            f'{metric["name"]} ({metric["id"]})', body, config, "metrics", route, "../../..",
            description=(metric["name"] + ": " + metric["summary"])[:160].rsplit(" ", 1)[0],
            head_extra=alternates("/metrics/" + metric["slug"] + "/"), lang="cs"
        )

    method_sections = []
    for method in methods:
        formula = render_math_equation(method["formula"]) if method.get("formula") else ""
        method_sections.append(
            f'<section id="method-{html.escape(method["id"], quote=True)}"><h2>{html.escape(method["name"])}</h2><p class="eyebrow">{html.escape(method["category"])}</p>'
            f'<p>{html.escape(method["description"])}</p>{formula}<p><strong>Používají metriky:</strong> {html.escape(", ".join(method["used_by"]))}</p>'
            f'<ul>{"".join(f"<li>{html.escape(x)}</li>" for x in method["considerations"])}</ul></section>'
        )
    methods_body = (
        '<section class="page-hero"><p class="page-hero-kicker">Výpočetní vrstva</p><h1>Matematické a výpočetní metody</h1>'
        '<p class="page-hero-lead">Metody nejsou metriky. Jedna metoda může podporovat více metrik a jedna metrika může kombinovat více metod.</p></section>'
        + '<div id="method-catalogue">' + "".join(method_sections) + "</div>"
    )
    output["cs/methods/index.html"] = html_page(
        "Matematické a výpočetní metody", methods_body, config, "methods", "/cs/methods/", "../..",
        description="Matematické, statistické, informačně-teoretické, vektorové, grafové a vyhledávací metody používané v DIO-MF.",
        head_extra=alternates("/methods/") + render_method_catalog_jsonld(methods, config["site_url"], "cs"), lang="cs"
    )
    return output

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument(
        "--publication-id",
        help="Build one registered publication manifest instead of the primary publication.",
    )
    args = parser.parse_args()
    try:
        framework, metrics, methods, references, publication, publication_records, publication_registry = load_and_validate(args.publication_id)
        site_config = load_site_config()
        keyword_profiles = load_keyword_surface_profiles(site_config)
        if args.validate_only:
            print(f"Validated {len(metrics)} metric specifications, {len(methods)} methods, and {len(references)} references.")
            return 0
        metric_by_id = {item["id"]: item for item in metrics}
        method_by_id = {item["id"]: item for item in methods}
        tracked_markdown = {
            "README.md": render_readme(framework, metrics),
            "metrics/catalog.md": render_catalog(metrics),
            "methods/catalog.md": render_methods(methods, metric_by_id),
            "docs/architecture.md": render_architecture(framework),
        }
        for metric in metrics:
            tracked_markdown["metrics/" + metric["slug"] + ".md"] = metric_markdown(metric, metric_by_id, method_by_id)
        for relative, content in tracked_markdown.items():
            target = ROOT / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        if BUILD.exists():
            shutil.rmtree(BUILD)
        BUILD.mkdir(parents=True)
        markdown_outputs = {
            "README.md": render_readme(framework, metrics),
            "metrics/catalog.md": render_catalog(metrics),
            "methods/catalog.md": render_methods(methods, metric_by_id),
            "docs/architecture.md": render_architecture(framework),
        }
        for metric in metrics:
            markdown_outputs["metrics/" + metric["slug"] + ".md"] = metric_markdown(metric, metric_by_id, method_by_id)
        for relative, content in markdown_outputs.items():
            target = BUILD / "markdown" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        (BUILD / "paper.md").write_text(render_paper(framework, metrics, methods, references, publication), encoding="utf-8")
        write_json(BUILD / "metrics.json", {"framework_id": framework["id"], "version": framework["version"], "metrics": metrics})
        write_json(BUILD / "methods.json", {"framework_id": framework["id"], "version": framework["version"], "methods": methods})
        write_json(BUILD / "references.json", references)
        write_json(BUILD / "publication.json", publication)
        write_json(BUILD / "publications.json", export_publications_index(publication_records))

        english_pages = render_site(
            framework, metrics, methods, site_config, publication_registry, publication_records, keyword_profiles
        )
        locale_framework = read_json(ROOT / "locales" / "cs" / "framework.json")
        locale_metrics = read_json(ROOT / "locales" / "cs" / "metric-specifications.json")["metrics"]
        locale_methods = read_json(ROOT / "locales" / "cs" / "methods.json")["methods"]
        czech_pages = render_czech_site(locale_framework, locale_metrics, locale_methods, site_config)

        # Add reciprocal hreflang declarations and visible switches on paired routes.
        site_url = site_config["site_url"].rstrip("/")
        english_pages, czech_pages = add_paired_language_switches(
            english_pages, czech_pages, site_url
        )

        for relative, content in {**english_pages, **czech_pages}.items():
            target = BUILD / "site" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        write_json(BUILD / "site" / "cs" / "data" / "framework.json", locale_framework)
        write_json(BUILD / "site" / "cs" / "data" / "metrics.json", {"framework_id": framework["id"], "version": framework["version"], "metrics": locale_metrics})
        write_json(BUILD / "site" / "cs" / "data" / "methods.json", {"framework_id": framework["id"], "version": framework["version"], "methods": locale_methods})
        write_json(BUILD / "site" / "cs" / "data" / "metric-specifications.json", {"framework_id": framework["id"], "version": framework["version"], "metrics": locale_metrics})

        discovery = generate_discovery(framework, metrics, methods, site_config, publication_records)
        sitemap = discovery["sitemap.xml"]
        sitemap = sitemap.replace(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        )
        localized_routes = ["/", "/metrics/", "/methods/"] + ["/metrics/" + item["slug"] + "/" for item in metrics]
        for route in localized_routes:
            en_url = site_url + route
            cs_url = site_url + "/cs" + route
            alternates = (
                f'<xhtml:link rel="alternate" hreflang="en" href="{html.escape(en_url, quote=True)}" />'
                f'<xhtml:link rel="alternate" hreflang="cs" href="{html.escape(cs_url, quote=True)}" />'
            )
            sitemap = sitemap.replace(f"<loc>{en_url}</loc>", f"<loc>{en_url}</loc>{alternates}")
            sitemap = sitemap.replace("</urlset>", f"<url><loc>{cs_url}</loc>{alternates}</url></urlset>")
        discovery["sitemap.xml"] = sitemap

        cs_llms = [
            "# Metodika měření DIO (DIO-MF)", "",
            "> Multimetrická metodika pozorování, popisu, porovnávání a výzkumu konfigurací digitální identity.", "",
            "## Česká verze", "",
            "- Přehled: " + site_url + "/cs/",
            "- Katalog metrik: " + site_url + "/cs/metrics/",
            "- Katalog metod: " + site_url + "/cs/methods/",
            "- Strojová data metrik: " + site_url + "/cs/data/metric-specifications.json",
            "- Strojová data metod: " + site_url + "/cs/data/methods.json",
            "- Anglický zdrojový repozitář: https://github.com/dan-beranek/dio-measurement-framework", "",
            "## Metodický princip", "", locale_framework["principle"], "",
            "## Metriky", ""
        ]
        for item in locale_metrics:
            cs_llms.append(f'- {item["id"]} — {item["name"]}: {item["summary"]}')
        cs_llms += ["", "## Metody", ""]
        for item in locale_methods:
            cs_llms.append(f'- {item["name"]} ({item["id"]}): {item["description"]}')
        discovery["cs/llms.txt"] = "\n".join(cs_llms) + "\n"
        discovery["cs/llms-full.txt"] = "\n".join(cs_llms + ["", "## Omezení", "", "Zařazení do katalogu samo o sobě neznamená empirickou validaci. CMPA je analytická vrstva, nikoli metrika nebo kompozitní index."]) + "\n"

        build_vocabulary(ROOT, BUILD / "site" / "dio-mf")

        for relative, content in discovery.items():
            target = BUILD / "site" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        indexnow_key = "019afcc7305b13a22b2760f8f18b34b6"
        indexnow_key_source = ROOT / "site" / (indexnow_key + ".txt")
        if not indexnow_key_source.is_file():
            raise FileNotFoundError(f"Missing IndexNow verification file: {indexnow_key_source}")
        published_key = indexnow_key_source.read_text(encoding="utf-8").strip()
        if published_key != indexnow_key:
            raise ValueError("The DIO-MF IndexNow verification file does not match the configured host key.")
        key_target = BUILD / "site" / (indexnow_key + ".txt")
        key_target.write_text(indexnow_key + "\n", encoding="utf-8")

        for record in publication_records:
            manifest = record["manifest"]
            page = render_publication_page_content(
                framework,
                metrics,
                methods,
                references,
                manifest,
                render_math_equation,
                STATUS,
                site_config,
            )
            relative = record["route"] + "index.html"
            page_args = {
                "title": page["title"],
                "body": page["body"],
                "site_config": site_config,
                "active_page": "publications",
                "canonical_path": page["canonical_path"],
                "description": page["description"],
                "head_extra": page["head_extra"],
                "body_class": page["body_class"],
                "keyword_metadata": keyword_profiles["by_path"][relative],
            }
            preview_html = html_page(**page_args, base="../../../../site")
            preview_target = BUILD / "previews" / relative
            preview_target.parent.mkdir(parents=True, exist_ok=True)
            preview_target.write_text(preview_html, encoding="utf-8")
            if manifest["release_status"] == "released" and manifest["document_status"] == "released":
                public_html = html_page(**page_args, base=page["base"])
                public_target = BUILD / "site" / relative
                public_target.parent.mkdir(parents=True, exist_ok=True)
                public_target.write_text(public_html, encoding="utf-8")

            full_text_config = manifest.get("full_text")
            if full_text_config:
                source_path = (ROOT / full_text_config["source"]).resolve()
                full_text_markdown = source_path.read_text(encoding="utf-8")
                prepared_full_text_markdown = normalize_full_text_markdown(full_text_markdown)
                if record["primary"]:
                    (BUILD / "full-text-source.md").write_text(full_text_markdown, encoding="utf-8")
                    (BUILD / "full-text.md").write_text(prepared_full_text_markdown, encoding="utf-8")
                rendered_markdown, toc_html = render_markdown_document(prepared_full_text_markdown)
                manuscript_title = next(
                    (
                        line[2:].strip()
                        for line in full_text_markdown.splitlines()
                        if line.startswith("# ") and not line.startswith("## ")
                    ),
                    manifest["title"],
                )
                full_text_route = publication_full_text_route(manifest)
                full_text_body = (
                    '<nav class="publication-format-links" aria-label="Publication views">'
                    '<a href="../">Structured overview</a>'
                    '<span class="publication-format-current" aria-current="page">Full-text manuscript</span>'
                    '</nav>'
                    + toc_html
                    + '<article class="full-text-document">' + rendered_markdown + '</article>'
                )
                full_text_relative = full_text_route + "index.html"
                full_text_args = {
                    "title": manuscript_title + " — Full-text manuscript",
                    "body": full_text_body,
                    "site_config": site_config,
                    "active_page": "publications",
                    "canonical_path": "/" + full_text_route,
                    "description": framework["abstract"],
                    "body_class": "page--full-text",
                    "keyword_metadata": keyword_profiles["by_path"][full_text_relative],
                }
                preview_full_text = html_page(**full_text_args, base="../../../../../site")
                preview_full_text_target = BUILD / "previews" / full_text_relative
                preview_full_text_target.parent.mkdir(parents=True, exist_ok=True)
                preview_full_text_target.write_text(preview_full_text, encoding="utf-8")
                if manifest["release_status"] == "released" and manifest["document_status"] == "released":
                    public_full_text = html_page(
                        **full_text_args,
                        base="../../../../",
                    )
                    public_full_text_target = BUILD / "site" / full_text_relative
                    public_full_text_target.parent.mkdir(parents=True, exist_ok=True)
                    public_full_text_target.write_text(public_full_text, encoding="utf-8")
        write_json(BUILD / "site" / "data" / "metrics.json", {"framework_id": framework["id"], "version": framework["version"], "metrics": metrics})
        write_json(BUILD / "site" / "data" / "methods.json", {"framework_id": framework["id"], "version": framework["version"], "methods": methods})
        write_json(BUILD / "site" / "data" / "publications.json", export_publications_index(publication_records))
        write_json(BUILD / "site" / "data" / "keyword-metadata.json", keyword_profiles["manifest"])
        print(f"Generated {len(metrics)} metric specifications, the paper draft, web-publication previews, JSON exports, and static frontend.")
        return 0
    except Exception as exc:
        print(f"DIO-MF build failed: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
