# DIO Measurement Framework (DIO-MF)

**A Multi-Metric Methodology for Observing Digital Identity Configurations**

## Methodological principle

> **Metrická hodnota je agregovaný popis. Metrická konfigurace je předmět pozorování. Vzájemné konfigurace napříč metrikami jsou předmětem výzkumu.**

> A metric value is an aggregate description. A metric configuration is the object of observation. Relationships between configurations across metrics are the subject of research.

DIO-MF is a multi-metric framework. It does not reduce digital identity to one composite score. Metric configurations, underlying observations, distributions, relations, and cross-metric patterns are preserved as research objects.

## Explore

- Metric catalogue: individual metric specifications, equations, legends, interpretation, context, and open questions.
- Methods catalogue: mathematical and computational methods, distinct from metrics.
- Framework architecture: research orientation, identity layers, and analytical structure.
- Canonical JSON source: data/framework.json, data/metrics/, data/methods.json, data/publication.json

## One source, multiple outputs

Canonical JSON is validated against JSON Schema. The build pipeline generates Markdown, a methodological paper draft, consolidated JSON exports, and a static frontend. PDF and Zenodo publication remain disabled until the methodology is ready for release.

Run locally: python -m pip install -r requirements.txt && python scripts/build.py

## DIO/ODI research corpus

- https://danielberanek.cz/manifest-dio/
- https://github.com/dan-beranek/dio-odi-reference-model
- https://doi.org/10.5281/zenodo.24085589
- https://orcid.org/0009-0004-0050-0264
