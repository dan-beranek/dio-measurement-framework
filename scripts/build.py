#!/usr/bin/env python3
"""Validate canonical DIO-MF JSON and generate Markdown, paper, JSON exports and frontend."""
from __future__ import annotations
import argparse, html, json, shutil, sys
from pathlib import Path
from jsonschema import Draft202012Validator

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

def write_json(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def md_list(items):
    return "\n".join(f"- {item}" for item in items) if items else "_Not specified._"

def md_legend(rows):
    if not rows:
        return "_No symbols are defined for this conceptual candidate._"
    lines = ["| Symbol | Meaning |", "|---|---|"]
    for row in rows:
        lines.append("| " + row["symbol"].replace("|", "\\|") + " | " + row["description"].replace("|", "\\|") + " |")
    return "\n".join(lines)

def load_and_validate():
    framework = read_json(DATA / "framework.json")
    metrics = [read_json(path) for path in sorted((DATA / "metrics").glob("*.json"))]
    methods = read_json(DATA / "methods.json")["methods"]
    references = read_json(DATA / "references.json")
    publication = read_json(DATA / "publication.json")
    names = ("framework", "metric", "method", "references", "publication")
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
    Draft202012Validator(schemas["publication"]).validate(publication)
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
    if publication["release_status"] == "released" and not publication["doi"].get("version"):
        raise ValueError("A released preprint must have a version-specific DOI.")
    if publication["archive"].get("enabled") and publication["release_status"] != "released":
        raise ValueError("Zenodo archive cannot be enabled before publication release.")
    metrics.sort(key=lambda item: item["order"])
    methods.sort(key=lambda item: item["name"].casefold())
    return framework, metrics, methods, references, publication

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
        framework["abstract"], "", "## Explore the framework", "",
        "- Metric catalogue: individual metric specifications, equations, legends, interpretation, context, and open questions.",
        "- Methods catalogue: mathematical and computational methods, distinct from metrics.",
        "- Framework architecture: research orientation, identity layers, and analytical structure.",
        "- Canonical JSON source: data/framework.json, data/metrics/, data/methods.json, data/publication.json.",
        "- Publishing and DOI workflows: docs/publishing.md — separate Zenodo records for the source repository and the PDF preprint.",
        "- Rights and licensing review: docs/rights-and-licensing.md — an explicit, scope-bound checkpoint before publication.", "",
        "## Metric inventory", "", "| ID | Metric | Status |", "|---|---|---|"
    ]
    for metric in metrics:
        lines.append(f"| {metric['id']} | {metric['name']} | {STATUS[metric['status']]} |")
    lines += [
        "", "## One source, multiple outputs", "",
        "Canonical JSON records are validated against JSON Schema. The build pipeline generates repository-facing Markdown, a methodological paper draft, consolidated JSON exports, and a static frontend. PDF and Zenodo publication remain disabled until the methodology and its references are ready for release.", "",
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
        "DIO-MF is not a single-index model. It is a multi-metric measurement and analytical framework in which metric configurations and relationships across metric outputs constitute primary objects of observation and research.", "",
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
                "### Core measurement objects", "", "| Object | Role in the framework |", "|---|---|",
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
              "The initial reference registry records the DIO/ODI framework relationship. Individual metric constructs and calculation methods require targeted literature review before this draft is treated as a literature-grounded or empirically validated methodology.", ""]
    for reference in references:
        doi = " https://doi.org/" + reference["doi"] if reference.get("doi") else ""
        parts.append(f"- {reference['authors'][0]} ({reference['year']}). *{reference['title']}*. {reference['url']}.{doi}")
    parts += ["", "## Development status and next research steps", "",
              "This initial version establishes the data model, methodological architecture, and provisional metric/method inventories. It does not claim that all listed metrics are operationally specified or empirically validated.", "",
              "The next stages are to complete metric-specific operational contracts, review the literature supporting each construct and calculation method, define evaluation datasets and ground truth where applicable, test repeatability, and record comparability conditions. Results should continue to preserve metric configurations and cross-metric patterns rather than collapsing them into a single index.", ""]
    return "\n".join(parts)

def html_page(title, body, base="."):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="DIO Measurement Framework: a multi-metric methodology for observing digital identity configurations.">
<title>{html.escape(title)} | DIO-MF</title><link rel="stylesheet" href="{base}/assets/site.css">
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script></head>
<body><header><a class="brand" href="{base}/index.html">DIO-MF</a><nav><a href="{base}/index.html">Overview</a><a href="{base}/metrics/index.html">Metrics</a><a href="{base}/methods/index.html">Methods</a><a href="https://github.com/dan-beranek/dio-measurement-framework">GitHub</a></nav></header>
<main>{body}</main><footer><span>DIO Measurement Framework · Methodological draft</span><a href="https://danielberanek.cz/manifest-dio/">DIO/ODI research corpus</a></footer></body></html>"""

CSS = """*{box-sizing:border-box}html{font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#151515;background:#fff;line-height:1.62}body{margin:0}header{min-height:64px;border-bottom:1px solid #e8e8e8;display:flex;align-items:center;justify-content:space-between;padding:12px max(24px,calc((100vw - 1120px)/2));gap:24px}.brand{font-weight:800;letter-spacing:-.04em;font-size:20px;color:#111;text-decoration:none}nav{display:flex;gap:22px;flex-wrap:wrap}nav a,footer a{color:#333;text-decoration:none;font-size:14px}main{max-width:1120px;margin:0 auto;padding:52px 24px 80px}.hero{max-width:900px;padding:24px 0 42px}h1{font-size:clamp(34px,5vw,58px);letter-spacing:-.055em;line-height:1.06;margin:0 0 16px}h2{font-size:27px;letter-spacing:-.035em;line-height:1.2}.subtitle{font-size:20px;color:#555;margin:0 0 24px}.eyebrow{font-size:11px;text-transform:uppercase;letter-spacing:.11em;font-weight:700;color:#686868}.lead{font-size:18px;max-width:850px;color:#303030}.principle{border-left:3px solid #222;padding:16px 22px;margin:30px 0;background:#f7f7f7}.principle strong{font-size:21px;line-height:1.45}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.metric-card{display:block;color:inherit;text-decoration:none;border:1px solid #e5e5e5;border-radius:8px;padding:19px;background:#fff}.metric-card:hover{border-color:#999;background:#fafafa}.metric-card h3{font-size:18px;line-height:1.25;margin:14px 0 8px}.metric-card p{color:#555;font-size:14px}.status{font-size:11px;color:#666}.metric-list{border-top:1px solid #ddd;margin-top:28px}.metric-row{display:flex;align-items:center;gap:18px;padding:17px 12px;border-bottom:1px solid #e5e5e5;text-decoration:none;color:#111}.metric-name{flex:1}.metric-name small{display:block;color:#777}.metric-id{font-size:12px;font-weight:800;background:#eee;border-radius:4px;padding:5px 8px}.metric-heading{display:flex;align-items:center;gap:18px;margin-bottom:22px}.metric-heading h1{font-size:40px;margin-bottom:6px}.two-col{display:grid;grid-template-columns:1fr 1fr;gap:38px}.layer-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.layer-grid article{border-top:1px solid #ccc;padding:18px 0}.note{border:1px solid #ddd;padding:22px;border-radius:6px;margin:44px 0}section{margin:36px 0}li{margin:5px 0}.equation{overflow-x:auto;background:#f8f8f8;padding:18px;border-radius:5px;margin:16px 0}.table-wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:9px 10px;border-bottom:1px solid #e5e5e5;vertical-align:top}th{background:#f7f7f7}footer{border-top:1px solid #e5e5e5;padding:20px max(24px,calc((100vw - 1120px)/2));display:flex;justify-content:space-between;gap:20px;color:#777;font-size:13px}@media(max-width:760px){header{align-items:flex-start;flex-direction:column}nav{gap:14px}.grid,.layer-grid,.two-col{grid-template-columns:1fr}.metric-heading h1{font-size:31px}main{padding-top:32px}}"""

def render_site(framework, metrics, methods):
    output = {}
    cards, rows = [], []
    for metric in metrics:
        cards.append(f'<a class="metric-card" href="metrics/{metric["slug"]}/index.html"><span class="metric-id">{html.escape(metric["id"])}</span><span class="status">{html.escape(STATUS[metric["status"]])}</span><h3>{html.escape(metric["name"])}</h3><p>{html.escape(metric["summary"])}</p><small>{html.escape(metric["area"])}</small></a>')
        rows.append(f'<a class="metric-row" href="{metric["slug"]}/index.html"><span class="metric-id">{html.escape(metric["id"])}</span><span class="metric-name"><strong>{html.escape(metric["name"])}</strong><small>{html.escape(metric["area"])}</small></span><span class="status">{html.escape(STATUS[metric["status"]])}</span></a>')
    hero = f'<section class="hero"><p class="eyebrow">Digital Identity Optimization / Ontology of Digital Identity</p><h1>{html.escape(framework["title"])}</h1><p class="subtitle">{html.escape(framework["subtitle"])}</p><div class="principle"><p class="eyebrow">Methodological principle</p><strong>{html.escape(framework["principle"]["cs"])}</strong><p>{html.escape(framework["principle"]["en"])}</p></div><p class="lead">{html.escape(framework["abstract"])}</p><p><a href="metrics/index.html">Explore metrics →</a></p></section>'
    orientations = "".join(f'<section><p class="eyebrow">{html.escape(item["title"])}</p><p>{html.escape(item["description"])}</p></section>' for item in framework["research_orientations"])
    layers = "".join(f'<article><h3>{html.escape(item["title"])}</h3><p>{html.escape(item["description"])}</p></article>' for item in framework["identity_layers"])
    body = hero + f'<section><h2>Complementary observations, not one index</h2><p>{len(metrics)} initial metric specifications</p><div class="grid">{"".join(cards)}</div></section><div class="two-col">{orientations}</div><section><h2>Identity representation layers</h2><div class="layer-grid">{layers}</div></section><section class="note"><h2>Specification maturity</h2><p>Catalogue inclusion does not imply empirical validation. Each metric records its own status, inputs, calculation approach, interpretation boundaries, and open questions.</p></section>'
    output["index.html"] = html_page(framework["title"], body)
    output["metrics/index.html"] = html_page("Metric catalogue", '<p class="eyebrow">Metric architecture</p><h1>Metric catalogue</h1><p class="lead">Complementary metrics for observing different properties of digital identity configurations. Status indicates specification maturity, not relative quality.</p><div class="metric-list">' + "".join(rows) + "</div>", "..")
    for metric in metrics:
        latex = metric["equation"].get("latex")
        eq_html = f'<div class="equation">\\[{latex}\\]</div>' if latex else f'<p class="note">{html.escape(metric["equation"]["plain"])}</p>'
        legend = "".join(f'<tr><td><code>{html.escape(item["symbol"])}</code></td><td>{html.escape(item["description"])}</td></tr>' for item in metric["equation"]["legend"])
        body = (
            f'<p class="eyebrow"><a href="../index.html">Metrics</a> / {html.escape(metric["id"])}</p><div class="metric-heading"><span class="metric-id">{html.escape(metric["id"])}</span><div><h1>{html.escape(metric["name"])}</h1><p class="subtitle">{html.escape(metric["area"])} · {html.escape(STATUS[metric["status"]])}</p></div></div>'
            f'<p class="lead">{html.escape(metric["summary"])}</p><section><h2>What it observes</h2><p>{html.escape(metric["phenomenon"])}</p></section>'
            f'<section><h2>Equation</h2>{eq_html}<p>{html.escape(metric["equation"]["plain"])}</p><h3>Equation legend</h3><div class="table-wrap"><table><thead><tr><th>Symbol</th><th>Meaning</th></tr></thead><tbody>{legend}</tbody></table></div><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["equation"]["notes"])}</ul></section>'
            f'<section><h2>Inputs</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["inputs"])}</ul></section>'
            f'<section><h2>Calculation procedure</h2><ol>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["calculation"])}</ol></section>'
            f'<section><h2>Outputs to preserve</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["outputs"])}</ul></section>'
            f'<section><h2>Interpretation</h2><p><strong>May indicate:</strong> {html.escape(metric["interpretation"]["may_indicate"])}</p><p><strong>Must not establish:</strong> {html.escape(metric["interpretation"]["must_not_establish"])}</p></section>'
            f'<section><h2>Broader context</h2><p>{html.escape(metric["context"])}</p></section>'
            f'<section><h2>Related metrics and methods</h2><p><strong>Metrics:</strong> {html.escape(", ".join(metric["related_metrics"]))}</p><p><strong>Methods:</strong> {html.escape(", ".join(metric["methods"]))}</p><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["cross_metric_questions"])}</ul></section>'
            f'<section><h2>Open specification questions</h2><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in metric["open_questions"])}</ul></section>'
        )
        output[f"metrics/{metric['slug']}/index.html"] = html_page(metric["name"], body, "../..")
    method_sections = []
    for method in methods:
        formula = f'<div class="equation">\\[{method["formula"]}\\]</div>' if method.get("formula") else ""
        method_sections.append(f'<section><h2>{html.escape(method["name"])}</h2><p class="eyebrow">{html.escape(method["category"])}</p><p>{html.escape(method["description"])}</p>{formula}<p><strong>Used by:</strong> {html.escape(", ".join(method["used_by"]))}</p><ul>{"".join(f"<li>{html.escape(x)}</li>" for x in method["considerations"])}</ul></section>')
    output["methods/index.html"] = html_page("Methods catalogue", '<p class="eyebrow">Calculation layer</p><h1>Mathematical and computational methods</h1><p class="lead">Methods are not metrics. One method may support several metrics, and one metric may combine several methods.</p>' + "".join(method_sections), "..")
    output["assets/site.css"] = CSS
    return output

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    try:
        framework, metrics, methods, references, publication = load_and_validate()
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
        for relative, content in render_site(framework, metrics, methods).items():
            target = BUILD / "site" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        write_json(BUILD / "site" / "data" / "metrics.json", {"framework_id": framework["id"], "version": framework["version"], "metrics": metrics})
        write_json(BUILD / "site" / "data" / "methods.json", {"framework_id": framework["id"], "version": framework["version"], "methods": methods})
        print(f"Generated {len(metrics)} metric specifications, the paper draft, JSON exports, and static frontend.")
        return 0
    except Exception as exc:
        print(f"DIO-MF build failed: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
