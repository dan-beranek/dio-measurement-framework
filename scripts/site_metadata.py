#!/usr/bin/env python3
"""Generate discovery, crawler, social and structured metadata for DIO-MF."""
from __future__ import annotations
import html
import json
from xml.etree.ElementTree import Element, SubElement, tostring

SITE = "https://method.danielberanek.cz"
AUTHOR = "https://danielberanek.cz/#person"
HUB = "https://danielberanek.cz/manifest-dio/"
OG_IMAGE = "https://vocab.danielberanek.cz/assets/social/og-image.png"
FAVICON = "/favicon.svg"

def _url(path):
    return SITE + (path if path.startswith("/") else "/" + path)

def render_head(site_config, title, description, canonical_path, page_type="WebPage", keyword_metadata=None, lang="en"):
    name = site_config["site_name"]
    canonical = _url(canonical_path)
    desc = description or "DIO Measurement Methodology: digital identity metrics, measurement constructs, computational methods, and cross-metric pattern analysis."
    graph = [
        {"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":name,"inLanguage":lang,"publisher":{"@id":AUTHOR}},
        {"@type":"Person","@id":AUTHOR,"name":"Daniel Beránek","url":"https://danielberanek.cz/","sameAs":["https://orcid.org/0009-0004-0050-0264","https://danielberanek.cz/manifest-dio/"]},
        {"@type":"CreativeWork","@id":SITE+"/#framework","name":name,"alternateName":"DIO-MF","url":SITE+"/","description":desc,"author":{"@id":AUTHOR},"isPartOf":{"@id":"https://danielberanek.cz/manifest-dio/"},"about":[{"@type":"Thing","name":"Digital Identity Optimization"},{"@type":"Thing","name":"Ontology of Digital Identity"},{"@type":"Thing","name":"Digital identity measurement"}],"identifier":[{"@type":"PropertyValue","propertyID":"GitHub repository","value":"https://github.com/dan-beranek/dio-measurement-framework"}]},
        {"@type":page_type,"@id":canonical+"#webpage","url":canonical,"name":title,"description":desc,"inLanguage":lang,"isPartOf":{"@id":SITE+"/#website"},"about":{"@id":SITE+"/#framework"},"author":{"@id":AUTHOR},"publisher":{"@id":AUTHOR},"primaryImageOfPage":{"@type":"ImageObject","url":OG_IMAGE}}
    ]
    payload = json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
    esc = html.escape
    keyword_head = ""
    if keyword_metadata:
        keyword_list = keyword_metadata["keywords"]
        keyword_node = {
            "@context": "https://schema.org",
            "@id": canonical + "#webpage",
            "keywords": keyword_list,
        }
        keyword_payload = json.dumps(keyword_node, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        keyword_head = (
            f'<meta name="keywords" content="{esc(", ".join(keyword_list), quote=True)}">\n'
            f'<meta name="dio-odi:keyword-profile" content="{esc(keyword_metadata["profile_id"], quote=True)}">\n'
            f'<meta name="dio-odi:keyword-registry-version" content="{esc(keyword_metadata["registry_version"], quote=True)}">\n'
            '<link rel="describedby" type="application/json" href="/data/keyword-metadata.json" title="Resolved page metadata and keyword profiles">\n'
            '<script type="application/ld+json" data-dio-odi-keyword-surface="true">' + keyword_payload + '</script>\n'
        )
    llms_path = "/cs/llms.txt" if lang == "cs" else "/llms.txt"
    llms_full_path = "/cs/llms-full.txt" if lang == "cs" else "/llms-full.txt"
    return (
        f'<meta name="author" content="Daniel Beránek">\n'
        f'<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">\n'
        f'{keyword_head}'
        f'<meta property="og:type" content="website"><meta property="og:site_name" content="{esc(name, quote=True)}">\n'
        f'<meta property="og:title" content="{esc(title, quote=True)}"><meta property="og:description" content="{esc(desc, quote=True)}">\n'
        f'<meta property="og:url" content="{esc(canonical, quote=True)}"><meta property="og:image" content="{OG_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
        f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title, quote=True)}"><meta name="twitter:description" content="{esc(desc, quote=True)}"><meta name="twitter:image" content="{OG_IMAGE}">\n'
        f'<meta property="og:image:alt" content="DIO/ODI Reference Model — six-node network symbol on a dark background">\n'
        f'<meta name="twitter:image:alt" content="DIO/ODI Reference Model — six-node network symbol on a dark background">\n'
        f'<link rel="icon" href="{FAVICON}" type="image/svg+xml">\n'
        f'<link rel="manifest" href="/site.webmanifest"><link rel="sitemap" type="application/xml" href="/sitemap.xml">\n'
        f'<link rel="ard" href="/.well-known/ard.json" type="application/json">\n'
        f'<link rel="ai-catalog" href="/.well-known/ai-catalog.json" type="application/ai-catalog+json">\n'
        f'<link rel="alternate" type="text/plain" href="{llms_path}" title="LLM site summary"><link rel="alternate" type="text/plain" href="{llms_full_path}" title="Full LLM site description">\n'
        f'<script type="application/ld+json">{payload}</script>'
    )

def _xml_sitemap(urls):
    root=Element("urlset",{"xmlns":"http://www.sitemaps.org/schemas/sitemap/0.9"})
    for path in sorted(set(urls)):
        node=SubElement(root,"url"); SubElement(node,"loc").text=_url(path)
    return '<?xml version="1.0" encoding="UTF-8"?>\n'+tostring(root,encoding="unicode")

def generate_discovery(framework, metrics, methods, site_config, publication_records):
    site_name=site_config["site_name"]
    pages=["/","/metrics/","/methods/","/publications/","/dio-mf/"]
    pages += [f'/metrics/{m["slug"]}/' for m in metrics]
    for record in publication_records:
        manifest=record["manifest"]
        if manifest.get("release_status")=="released" and manifest.get("document_status")=="released":
            pages.append("/"+record["route"])
            full_text = manifest.get("full_text")
            if full_text:
                pages.append("/"+record["route"]+full_text["route"])
    metric_url=_url("/data/metrics.json")
    methods_url=_url("/data/methods.json")
    pubs_url=_url("/data/publications.json")
    framework_url=_url("/")
    entries=[
      {"@context":"https://agenticresourcediscovery.org/context/v1","identifier":"urn:air:method.danielberanek.cz:framework:dio-mf","displayName":"DIO Measurement Methodology","type":"text/html","url":framework_url,"description":framework["abstract"],"version":framework["version"],"tags":["DIO","DIO-MF","digital identity","measurement methodology","multi-metric methodology","cross-metric pattern analysis"]},
      {"@context":"https://agenticresourcediscovery.org/context/v1","identifier":"urn:air:method.danielberanek.cz:dataset:dio-mf-metrics","displayName":"DIO-MF Metric Specifications","type":"application/json","url":metric_url,"description":f"Canonical machine-readable collection of {len(metrics)} provisional metric specifications, including observation targets, equations, inputs, calculation procedures, outputs and interpretation boundaries.","version":framework["version"],"tags":["DIO-MF","metrics","measurement","digital identity"]},
      {"@context":"https://agenticresourcediscovery.org/context/v1","identifier":"urn:air:method.danielberanek.cz:dataset:dio-mf-methods","displayName":"DIO-MF Mathematical and Computational Methods","type":"application/json","url":methods_url,"description":f"Machine-readable catalogue of {len(methods)} mathematical and computational methods used by DIO-MF metrics.","version":framework["version"],"tags":["DIO-MF","methods","computation","measurement"]},
      {"@context":"https://agenticresourcediscovery.org/context/v1","identifier":"urn:air:method.danielberanek.cz:registry:dio-mf-publications","displayName":"DIO-MF Publications Registry","type":"application/json","url":pubs_url,"description":"Registry of versioned web-first DIO-MF publications and their release status.","tags":["DIO-MF","publications","preprint","research outputs"]},
      {"@context":"https://agenticresourcediscovery.org/context/v1","identifier":"urn:air:danielberanek.cz:mcp:dio-odi-reference","displayName":"DIO/ODI MCP Reference Service","type":"application/mcp-server-card+json","url":"https://mcp.danielberanek.cz/mcp/server-card","description":"Related read-only MCP service exposing the DIO/ODI Reference Model, vocabulary and selected application mappings.","tags":["DIO/ODI","MCP","reference model"]}
    ]
    for record in publication_records:
      manifest=record["manifest"]
      if manifest.get("release_status")=="released" and manifest.get("document_status")=="released":
        version_label=f"{manifest['title']} v{manifest['version']}"
        structured_path="/"+record["route"]
        entries.append({
          "@context":"https://agenticresourcediscovery.org/context/v1",
          "identifier":f"urn:air:method.danielberanek.cz:publication:{manifest['id']}:structured",
          "displayName":version_label+" — Structured overview",
          "type":"text/html",
          "url":_url(structured_path),
          "description":"Structured overview generated from canonical DIO-MF JSON records, including metric specifications, equations, methods and interpretation boundaries.",
          "version":manifest["version"],
          "tags":["DIO-MF","preprint","structured-overview","methodology"]
        })
        full_text=manifest.get("full_text")
        if full_text:
          full_text_path=structured_path+full_text["route"]
          entries.append({
            "@context":"https://agenticresourcediscovery.org/context/v1",
            "identifier":f"urn:air:method.danielberanek.cz:publication:{manifest['id']}:full-text",
            "displayName":version_label+" — Full-text manuscript",
            "type":"text/html",
            "url":_url(full_text_path),
            "description":"Complete editorial manuscript for the DIO-MF preprint, including methodological argument, worked demonstration, references and appendices.",
            "version":manifest["version"],
            "tags":["DIO-MF","preprint","full-text","methodology"]
          })
    catalog={"specVersion":"0.9","host":{"displayName":"DIO Measurement Methodology","identifier":"method.danielberanek.cz","documentationUrl":SITE+"/"},"entries":[{k:v for k,v in e.items() if k!="_context" and k!="@context"} for e in entries]}
    llms=[
      "# DIO Measurement Methodology (DIO-MF)","",
      "> A multi-metric methodology for observing, describing, comparing, and researching digital identity configurations. Maintained by Daniel Beránek.","",
      "## Canonical entry points","",
      f"- Overview: {SITE}/",
      f"- Metric catalogue: {SITE}/metrics/",
      f"- Methods catalogue: {SITE}/methods/",
      f"- Publications registry: {SITE}/publications/",
      f"- DIO-MF RDF vocabulary: {SITE}/dio-mf/",
      f"- Vocabulary Turtle: {SITE}/dio-mf/vocabulary.ttl",
      f"- Vocabulary JSON-LD: {SITE}/dio-mf/vocabulary.jsonld",
      f"- GitHub source repository: https://github.com/dan-beranek/dio-measurement-framework",
      f"- DIO/ODI research hub: {HUB}",
      "- DIO/ODI Reference Model and vocabulary: https://vocab.danielberanek.cz/",
      "- DIO/ODI MCP: https://mcp.danielberanek.cz/",
      "- Full machine-readable context: "+SITE+"/llms-full.txt","",
      "## Methodology","",
      f"- Version: {framework['version']} (status: {framework['status']})",
      f"- Title: {framework['title']}",
      f"- Subtitle: {framework['subtitle']}",
      f"- Author: Daniel Beránek — {AUTHOR}",
      f"- ORCID: https://orcid.org/0009-0004-0050-0264",
      f"- Abstract: {framework['abstract']}",
      f"- Methodological principle: {framework['principle']['en']}",
      "- Metrics are complementary observations, not components of a universal composite score.",
      "- Metric configurations, element-level observations, distributions, relations and provenance remain inspectable.",
      "- Cross-Metric Pattern Analysis studies recurring structures and relationships across metric outputs.",
      "- Catalogue inclusion does not imply empirical validation or operational readiness.","",
      "## Current publication views",""
    ]
    for record in publication_records:
      manifest=record["manifest"]
      if manifest.get("release_status")=="released" and manifest.get("document_status")=="released":
        llms.append(f"- {manifest['title']} v{manifest['version']} — structured overview: {_url('/'+record['route'])}")
        full_text=manifest.get("full_text")
        if full_text:
          llms.append(f"- {manifest['title']} v{manifest['version']} — full-text manuscript: {_url('/'+record['route']+full_text['route'])}")
    llms += ["","## Machine-readable datasets","",
      f"- Metrics JSON: {metric_url}",
      f"- Methods JSON: {methods_url}",
      f"- Publications JSON: {pubs_url}",
      f"- DIO-MF RDF vocabulary: {SITE}/dio-mf/",
      f"- RDF Turtle: {SITE}/dio-mf/vocabulary.ttl",
      f"- RDF JSON-LD: {SITE}/dio-mf/vocabulary.jsonld",
      f"- Agent Resource Discovery: {_url('/.well-known/ard.json')}",
      f"- AI Catalog: {_url('/.well-known/ai-catalog.json')}",
      f"- Sitemap: {_url('/sitemap.xml')}","",
      "## Metric catalogue",""
    ]
    for m in metrics: llms.append(f"- {m['id']} — {m['name']}: {m['summary']} (status: {m['status']}; {metric_url}#"+m["id"]+")")
    llms += ["","## Mathematical and computational methods",""]
    for m in methods: llms.append(f"- {m['name']} ({m['id']}): {m['description']}")
    llms += ["","## Related DIO/ODI infrastructure","",
      "- Reference Model: https://vocab.danielberanek.cz/",
      "- Canonical vocabulary: https://vocab.danielberanek.cz/dio-odi/",
      "- MCP reference service: https://mcp.danielberanek.cz/",
      "- Research hub and manifesto: "+HUB,
      "- Author profile: https://danielberanek.cz/",""]
    full=llms+["## Detailed metric specifications",""]
    for m in metrics:
      full += [f"### {m['id']} — {m['name']}","",m["summary"],"",f"Observation target: {m['phenomenon']}","",f"Equation: {m['equation'].get('plain','')}","", "Inputs: "+"; ".join(m["inputs"]),"","Calculation: "+"; ".join(m["calculation"]),"","Outputs: "+"; ".join(m["outputs"]),"", "Interpretation may indicate: "+m["interpretation"]["may_indicate"],"","Must not establish: "+m["interpretation"]["must_not_establish"],"","Research questions: "+"; ".join(m["research_questions"]),"","Open questions: "+"; ".join(m["open_questions"]),""] 
    full += ["## Detailed method specifications",""]
    for m in methods: full += [f"### {m['name']}","",m["description"],"", "Category: "+m["category"],"", "Used by: "+", ".join(m["used_by"]),"", "Considerations: "+"; ".join(m["considerations"]),""]

    result={
      "robots.txt":"User-agent: *\nAllow: /\n\nSitemap: "+_url("/sitemap.xml")+"\nAgentmap: "+_url("/.well-known/ard.json")+"\n",
      "sitemap.xml":_xml_sitemap(pages),
      "llms.txt":"\n".join(llms)+"\n",
      "llms-full.txt":"\n".join(full)+"\n",
      ".well-known/ard.json":json.dumps({"entries":entries},ensure_ascii=False,indent=2)+"\n",
      ".well-known/ai-catalog.json":json.dumps(catalog,ensure_ascii=False,indent=2)+"\n",
      "favicon.svg":'''<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40" role="img" aria-label="DIO/ODI"><g fill="none" stroke="#154cff" stroke-width="1.6" stroke-linecap="round"><path d="M20 7 33 16 28 31 12 31 7 16Z M20 20 20 7 M20 20 33 16 M20 20 28 31 M20 20 12 31 M20 20 7 16"/></g><g fill="#f7f8fb" stroke="#080b12" stroke-width="1.6"><circle cx="20" cy="7" r="3"/><circle cx="33" cy="16" r="3"/><circle cx="28" cy="31" r="3"/><circle cx="12" cy="31" r="3"/><circle cx="7" cy="16" r="3"/><circle cx="20" cy="20" r="3"/></g></svg>''',
      "site.webmanifest":json.dumps({"name":site_name,"short_name":"DIO-MF","start_url":"/","display":"standalone","background_color":"#080b12","theme_color":"#111113","icons":[{"src":"/favicon.svg","sizes":"any","type":"image/svg+xml"}]},indent=2)+"\n"
    }
    return result
