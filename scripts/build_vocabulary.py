#!/usr/bin/env python3
"""Build the DIO-MF RDF vocabulary views from its canonical JSON source."""
from __future__ import annotations
import html
import json
from pathlib import Path

BASE = "https://method.danielberanek.cz/dio-mf/"
RDF = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"
RDFS = "http://www.w3.org/2000/01/rdf-schema#"
OWL = "http://www.w3.org/2002/07/owl#"
SKOS = "http://www.w3.org/2004/02/skos/core#"
XSD = "http://www.w3.org/2001/XMLSchema#"
DCT = "http://purl.org/dc/terms/"

def build(root: Path, output: Path) -> None:
    data = json.loads((root / "data" / "dio-mf-vocabulary.json").read_text(encoding="utf-8"))
    if data.get("schema_version") != "1.0.0" or data.get("namespace") != BASE:
        raise ValueError("Invalid DIO-MF vocabulary source metadata.")
    terms = data.get("terms", [])
    expected = {"MetricSpecification", "hasMetricSpecification", "hasSpecificationStatus", "usesMethod", "relatedMetric"}
    if {t.get("id") for t in terms} != expected or len(terms) != len(expected):
        raise ValueError("Expected exactly five declared DIO-MF vocabulary terms.")
    kinds = {"class": "owl:Class", "object_property": "owl:ObjectProperty", "datatype_property": "owl:DatatypeProperty"}
    for term in terms:
        if term.get("kind") not in kinds or not term.get("label") or not term.get("definition"):
            raise ValueError("Invalid term kind, label, or definition.")

    graph = [{
        "@id": BASE, "@type": "owl:Ontology",
        "dct:title": {"@value": data["title"], "@language": "en"}, "owl:versionInfo": data["vocabulary_version"],
        "dct:creator": {"@id": data["provenance"]["author_orcid"]},
        "dct:source": {"@id": data["provenance"]["framework_repository"]}
    }]
    for term in terms:
        node = {
            "@id": BASE + "#" + term["id"], "@type": kinds[term["kind"]],
            "rdfs:label": {"@value": term["label"], "@language": "en"},
            "rdfs:comment": {"@value": term["definition"], "@language": "en"}
        }
        if term.get("range"):
            node["rdfs:range"] = {"@id": term["range"] if term["range"].startswith("http") else BASE + "#" + term["range"]}
        if term.get("range_datatype"):
            node["rdfs:range"] = {"@id": term["range_datatype"]}
        if term.get("scope_note"):
            node["skos:scopeNote"] = {"@value": term["scope_note"], "@language": "en"}
        if term.get("allowed_values"):
            node["skos:example"] = [{"@value": value} for value in term["allowed_values"]]
        graph.append(node)
    context = {
        "owl": OWL, "rdfs": RDFS, "skos": SKOS, "dct": DCT, "rdf": RDF, "xsd": XSD,
    }
    jsonld = json.dumps({"@context": context, "@graph": graph}, ensure_ascii=False, indent=2) + "\n"

    lines = [
        "@prefix dio-mf: <" + BASE + "#> .",
        "@prefix owl: <" + OWL + "> .",
        "@prefix rdfs: <" + RDFS + "> .",
        "@prefix skos: <" + SKOS + "> .",
        "@prefix dct: <" + DCT + "> .",
        "",
        "<" + BASE + "> a owl:Ontology ;",
        '    dct:title "' + data["title"] + '"@en ;',
        '    owl:versionInfo "' + data["vocabulary_version"] + '" ;',
        '    dct:creator <' + data["provenance"]["author_orcid"] + '> ;',
        '    dct:source <' + data["provenance"]["framework_repository"] + '> .',
        ""
    ]
    for term in terms:
        lines += [
            "dio-mf:" + term["id"] + " a " + kinds[term["kind"]] + " ;",
            '    rdfs:label "' + term["label"].replace('"', '\\"') + '"@en ;',
            '    rdfs:comment "' + term["definition"].replace('"', '\\"') + '"@en'
        ]
        range_value = term.get("range") or term.get("range_datatype")
        if range_value:
            lines[-1] += " ;"
            if range_value.startswith("http"):
                lines.append("    rdfs:range <" + range_value + ">")
            else:
                lines.append("    rdfs:range dio-mf:" + range_value)
        if term.get("scope_note"):
            lines[-1] += " ;"
            lines.append('    skos:scopeNote "' + term["scope_note"].replace('"', '\\"') + '"@en')
        if term.get("allowed_values"):
            lines[-1] += " ;"
            examples = ", ".join('"' + value.replace('"', '\\"') + '"' for value in term["allowed_values"])
            lines.append("    skos:example " + examples)
        lines[-1] += " ."
        lines.append("")
    turtle = "\n".join(lines)

    sections = []
    for term in terms:
        tid = html.escape(term["id"], quote=True)
        sections.append(
            '<section id="' + tid + '"><h2>' + html.escape(term["label"]) +
            '</h2><p><code>' + html.escape(BASE + "#" + term["id"]) +
            '</code></p><p>' + html.escape(term["definition"]) + '</p></section>'
        )
    notes = "".join("<li>" + html.escape(note) + "</li>" for note in data.get("modelling_notes", []))
    page = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>DIO-MF Vocabulary</title><link rel="canonical" href="' + BASE + '">'
        '<link rel="alternate" type="text/turtle" href="vocabulary.ttl">'
        '<link rel="alternate" type="application/ld+json" href="vocabulary.jsonld">'
        '<style>body{max-width:900px;margin:3rem auto;padding:0 1.25rem;font:16px/1.6 system-ui;color:#171717}'
        'section{border-top:1px solid #ddd;padding:1rem 0}code{overflow-wrap:anywhere}</style>'
        '</head><body><h1>' + html.escape(data["title"]) + '</h1><p>Version ' +
        html.escape(data["vocabulary_version"]) + ' · Proposed vocabulary release</p>'
        '<p>Application vocabulary for DIO-MF metric specifications; separate from the canonical DIO/ODI concept vocabulary.</p>'
        '<p>Machine-readable: <a href="vocabulary.ttl">Turtle</a> · '
        '<a href="vocabulary.jsonld">JSON-LD</a></p>' + "".join(sections) +
        '<h2>Modelling notes</h2><ul>' + notes + '</ul>'
        '<p><a href="https://github.com/dan-beranek/dio-measurement-framework">Source repository</a> · '
        '<a href="https://orcid.org/0009-0004-0050-0264">Author ORCID</a></p></body></html>'
    )
    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(page, encoding="utf-8")
    (output / "vocabulary.ttl").write_text(turtle, encoding="utf-8")
    (output / "vocabulary.jsonld").write_text(jsonld, encoding="utf-8")

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    build(root, root / "build" / "site" / "dio-mf")
