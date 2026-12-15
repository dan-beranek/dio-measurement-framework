# DIO Measurement Methodology (DIO-MF)

**A multi-metric methodology for observing, describing, comparing, and researching metric configurations derived from observations of digital identity representations.**

DIO Measurement Methodology (DIO-MF) is a research and analytical framework for studying how digital identity is represented across structural, narrative, and relational layers. It treats the configuration behind a metric result—and the relationships between configurations across metrics—as the object of observation.

The project maintains inspectable, element-level observations, distributions, relationships, and provenance. It supports empirical research and evidence-based optimization hypotheses without reducing observations to a single composite score or prescribing a universal ideal metric configuration.

- **Project website:** <https://method.danielberanek.cz/>
- **Overview:** <https://method.danielberanek.cz/>
- **Metric catalogue:** <https://method.danielberanek.cz/metrics/>
- **Analytical methods:** <https://method.danielberanek.cz/methods/>
- **Publications:** <https://method.danielberanek.cz/publications/>
- **Zenodo Concept DOI (work-level):** <https://doi.org/10.5281/zenodo.25141903>
- **Zenodo Version DOI (v0.1.0):** <https://doi.org/10.5281/zenodo.25141904>
- **Source repository:** <https://github.com/dan-beranek/dio-measurement-framework>

> A metric value is an aggregate description. A metric configuration is the object of observation. Relationships between configurations across metrics are the subject of research.

## 1. Purpose and methodological position

DIO-MF addresses a limitation of score-centred measurement: an aggregate value may summarize an observation, but it does not by itself explain which elements, distributions, relations, or source conditions produced that value.

The methodology therefore distinguishes between:

1. **The entity and its representations.** An entity may have multiple digital representations, each observed within a declared scope and context.
2. **Metric observations and configurations.** A metric result is interpreted together with the underlying elements, distributions, relations, inputs, parameters, and provenance that make the result inspectable.
3. **Relationships across metrics.** Configurations and patterns recurring across metric outputs are examined in a separate analytical layer.

### Two complementary orientations

| Orientation | Main question | Purpose |
|---|---|---|
| **Research** | Which elements, relations, and configurations occur, recur, or appear load-bearing? | Identify and interpret structures, patterns, and deviations through empirical observation. |
| **Optimization** | Which observed gaps or underrepresented elements may justify further investigation? | Formulate evidence-based hypotheses about possible additions or interventions, then evaluate them against subsequent observations. |

Optimization is hypothesis-driven. A metric value does not automatically prescribe an intervention, and an observed gap is not by itself proof that adding an element will improve an outcome.

### Cross-Metric Pattern Analysis

**Cross-Metric Pattern Analysis (CMPA)** examines recurring or interacting configurations across metric outputs. It can investigate co-occurring elements, recurring combinations, associations, clusters, deviations, bridging elements, and temporal patterns.

CMPA is an analytical layer—not another metric, a ranking, or a composite score. Its purpose is to make relationships between metric configurations available for research without collapsing them into a single number.

### Three identity representation layers

DIO-MF distinguishes three complementary layers:

- **Structural:** explicit components such as names, identifiers, attributes, classifications, and factual claims.
- **Narrative:** descriptions, biographies, summaries, topical associations, and recurring semantic themes.
- **Relational:** connections among entities, sources, concepts, representations, and identity elements.

These layers provide an organizing perspective for metric definitions. They are not mutually exclusive compartments: a metric may observe one layer or relationships spanning multiple layers.

### Core methodological commitments

- **Multi-metric:** complementary metrics observe different properties and dimensions.
- **Non-composite:** metric values are not collapsed into a universal score, rank, or maturity index.
- **Configuration-oriented:** distributions, elements, and relations behind aggregate values remain inspectable.
- **Cross-metric:** relationships across metric outputs are investigated as a distinct analytical layer.
- **Empirical:** recurring configurations are discovered from observations rather than prescribed in advance.
- **Traceable:** sources, context, method versions, parameters, and observation time are retained.

## 2. Scope and interpretation limits

DIO-MF is intended to support the structured observation and analysis of digital identity representations and the metric configurations derived from them. It is not:

- a universal identity score, ranking, maturity scale, or composite index;
- a catalogue of universally validated metrics;
- a claim that a high value is always desirable or that one configuration is ideal in every context;
- an automatic recommendation engine that turns metric outputs directly into interventions;
- evidence of causality, factual correctness, trustworthiness, or real-world effectiveness merely because a metric produces a value.

Metric definitions specify what an observation may indicate and what it must not establish. Their equations, assumptions, inputs, calculation procedures, outputs, interpretation boundaries, and unresolved questions are part of the metric records.

**Development status matters.** Version 0.1.0 establishes the initial methodological architecture and a provisional catalogue of metric candidates and analytical methods. Catalogue inclusion does not imply empirical validation, standardization, predictive validity, or operational readiness. The status of each metric is declared individually in its canonical record.

## 3. Metric and method catalogues

### Metrics

The current catalogue contains **12 metric records**. Each record is maintained separately under `data/metrics/` and includes, as applicable:

- identifier, name, status, and analytical area;
- summary, observed phenomenon, and research questions;
- candidate equation, symbol legend, and equation notes;
- required inputs, calculation procedure, and outputs to preserve;
- interpretation boundaries: what the result may indicate and what it must not establish;
- relevant identity layers, related metrics, and analytical methods;
- cross-metric research questions and open specification questions.

The metric status is explicit and machine-validated. The schema distinguishes candidate, operationalization-required, experimental, operational, and validated-for-declared-scope states. These labels describe the state of a metric specification; they are not a ranking of entities or a combined maturity score.

Browse the [metric catalogue](https://method.danielberanek.cz/metrics/) or inspect the canonical records in [`data/metrics/`](https://github.com/dan-beranek/dio-measurement-framework/tree/main/data/metrics).

### Analytical and computational methods

The repository maintains a separate catalogue of **12 methods** in `data/methods.json`. It covers approaches used by the metric specifications, including vector comparison, information theory, graph analysis and learning, information retrieval, clustering, statistical association, model-internal analysis, and robustness analysis.

Method records describe their purpose, mathematical expression where applicable, associated metrics, and methodological considerations. A method is not itself a metric: it is a computational or analytical procedure that may support one or more metric definitions.

Browse the [methods catalogue](https://method.danielberanek.cz/methods/) or inspect [`data/methods.json`](data/methods.json).

## 4. Repository architecture

The repository is **JSON-first for methodology data**. Canonical records and their schemas drive the structured overview, metric and method catalogues, and machine-readable exports. The complete scholarly text is maintained separately as versioned editorial Markdown and rendered to a second HTML view; PDF and LaTeX are generated from that same text source. The two web views belong to one publication version but serve different reading needs.

| Path | Role |
|---|---|
| `data/framework.json` | Canonical framework identity, abstract, methodological principle, research orientations, identity layers, commitments, and manuscript sections. |
| `data/metrics/` | Individual canonical metric specifications. This is the source for the metric catalogue. |
| `data/methods.json` | Canonical catalogue of analytical and computational methods. |
| `data/references.json` | Bibliographic and research references used by the framework. |
| `data/publications.json` | Registry of publication records and their manifests. |
| `data/publication.json` | Manifest for the current DIO-MF preprint, including the structured and full-text views, manuscript source, version, publication state, and separate archive settings. |
| `publications/` | Versioned editorial full-text manuscripts; Revision 10 is the current complete text source for publication 0.1.0; Revision 9 is preserved as the earlier public editorial state. |
| `data/keyword_surface_profiles.json` | Pinned, approved projection of DIO/ODI Reference Model keyword profiles used for page-level discovery metadata on the website. |
| `schemas/` | JSON Schemas for canonical records, publication manifests, rights review, and editorial pipeline artefacts. |
| `scripts/` | Validation, deterministic generation, publication handling, metadata generation, rights checks, and editorial pipeline tooling. |
| `site/` | Website configuration and vendored presentation assets. `site/site.json` defines site identity and navigation; `site/site.css` provides the frontend stylesheet. |
| `docs/` | Operational documentation for publication, rights and licensing, and the AI-assisted editorial pipeline. |
| `prompts/` | Structured instructions for editorial work and critical review. |
| `tests/` | Automated tests for data validation, build output, publication handling, rights review, and editorial pipeline behaviour. |
| `.github/workflows/` | CI validation, GitHub Pages deployment, PDF preprint export, and versioned source-release workflows. |
| `rights-review.json` | Machine-readable rights profiles and publication-target approvals. |
| `CITATION.cff` | Citation metadata for the source repository. |
| `.zenodo.json` | Metadata used for the versioned source-repository archive. |
| `codemeta.json` | CodeMeta 4.0 JSON-LD description of the research-software source repository; it does not describe the preprint or PDF publication. |
| `CHANGELOG.md` and `RELEASE_NOTES/` | Project change history and version-specific source release notes. |
| `archive/initial-draft/` | Historical development drafts retained for context; canonical current definitions live in `data/`. |

### Canonical data and generated outputs

The intended data flow is:

```text
Canonical JSON records + JSON Schemas
                |
                v
       Validation and build
                |
        +-------+--------+
        |       |        |
        v       v        v
   Manuscript  JSON    Website
    Markdown  exports  frontend
        |       |        |
        +-------+--------+
                |
                v
       Review and publication
       through explicit gates
```

The generated files under `build/` are outputs, not independent sources of truth. In particular:

- `build/paper.md` is a JSON-generated working paper projection; it is not the complete scholarly manuscript.
- `build/full-text-source.md` is an exact copy of the versioned editorial manuscript registered in the publication manifest.
- `build/full-text.md` is a deterministic presentation-prepared version of that source. It typesets inline TeX expressions and is the shared input for full-text HTML, PDF, and LaTeX generation.
- `build/metrics.json`, `build/methods.json`, and `build/references.json` are generated catalogue exports.
- `build/site/` contains the generated website, including the overview, metric and method catalogues, publication catalogue, and machine-readable discovery resources.
- `build/previews/publications/` contains review previews of publication records. An unreleased preprint is not copied into the public publication route.
- `build/evidence/` contains deterministic evidence packages produced by the editorial pipeline.

Do not edit generated output as a substitute for changing its canonical source.

## 5. Build and development

The project uses Python 3.12 in CI. From the repository root, install the dependencies and run the validation and build commands:

```sh
python -m pip install -r requirements.txt

# Validate canonical records and schemas without generating output.
python scripts/build.py --validate-only

# Validate the rights-review manifest and its declared scopes.
python scripts/check_rights_review.py --validate-only

# Run the test suite.
python -m unittest discover -s tests -v

# Generate the manuscript, catalogue exports, previews, and website.
python scripts/build.py
```

The main build writes generated artefacts to `build/`. The directory is disposable and can be recreated from the canonical sources.

### Deterministic editorial evidence

The repository can prepare a structured evidence package for a later editorial pass:

```sh
python scripts/editorial_pipeline.py build-evidence
```

The package under `build/evidence/` binds the canonical records and schemas to SHA-256 digests, records protected methodological invariants, and declares permitted and prohibited claim classes. It contains no model-generated prose.

## 6. AI-assisted editorial workflow

AI is treated as an editorial instrument—not as an autonomous author of record, research validator, rights reviewer, or publisher.

The documented workflow separates:

1. deterministic evidence extraction from canonical records;
2. model-assisted manuscript editing against a versioned output schema;
3. automated structural and source-traceability validation;
4. independent critical review, with a separate review artefact;
5. authorial revision and explicit author approval;
6. the existing publication and rights-review gates.

The validators can check schema conformance, evidence-package binding, protected invariants, claim classes, and source references. They cannot establish that a claim is true or that a cited source substantively supports it. Human review remains necessary.

**No AI provider is called by the repository's CI pipeline.** The pipeline does not autonomously publish content, approve rights, create a GitHub Release, deposit material in Zenodo, or assign a DOI.

See [`docs/ai-editorial-pipeline.md`](docs/ai-editorial-pipeline.md) and the [editorial schemas](schemas/).

## 7. Publication model

DIO-MF uses a **web-first, dual-view** publication model. Each released version offers a structured overview generated from canonical JSON and a complete scholarly text rendered from versioned editorial Markdown. The structured overview helps readers absorb the main components and navigate directly to metric specifications; the full text carries the complete argument, methodological detail, demonstrations, references, and appendices. PDF and LaTeX are generated from the same Markdown source as the full-text HTML.

The repository distinguishes three publication targets:

| Target | Artefact | Purpose |
|---|---|---|
| **GitHub Pages** | Project website and, once released, the versioned HTML preprint | Public, navigable presentation of the methodology and its catalogues. |
| **GitHub Release / Zenodo software archive** | Versioned source-repository snapshot | Preservation and citation of a specific source-code and data release. |
| **Separate Zenodo preprint deposit** | Web-first preprint record, with optional PDF supplementary material | Publication and citation of the methodological paper. |

These targets are independent. A source-repository release does not publish the preprint; a preprint DOI does not require a GitHub Release. Each target has its own rights review and publication steps.

### Current publication state

Version **0.1.0** was released on 12 December 2026 with two linked pages: the [structured overview](https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/) and the [complete full-text manuscript](https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/full-text/). Its separate PDF-only Zenodo preprint deposit was published on 13 December 2026 as [DIO-MF 0.1.0](https://doi.org/10.5281/zenodo.25141904), under CC BY 4.0. The versioned source-repository archive remains an independent publication target and is not yet enabled.

For the authoritative state, see [`data/publication.json`](data/publication.json) and [`data/publications.json`](data/publications.json).

### Optional PDF export

The manual GitHub Actions workflow **Build DIO-MF full-text PDF and LaTeX** generates `DIO-MF-v0.1.0-Full-Text.pdf` and `DIO-MF-v0.1.0-Full-Text.tex` from `build/full-text.md`, the same presentation-prepared Markdown input used for the full-text HTML. The exact editorial source and prepared Markdown are both retained in the artifact. Its output is a reviewable build artifact, not an automatically published download or Zenodo deposit.

See [`docs/publishing.md`](docs/publishing.md) for the complete publication and DOI sequence.

## 8. Rights and licensing

The repository uses a target-specific Rights and Licensing Review. It records the rights basis and publication scope for stable asset categories and for each publication target.

The review is a publication checkpoint, **not an approval queue for every ordinary code or content change**. Changes that remain within an already approved rights profile—including routine revisions to authored text, metric records, schemas, generated HTML, CSS, tests, and build tooling—do not by themselves require a new review. A new review is required when the rights basis, third-party material, permissions, confidentiality, dependencies, or publication scope materially changes.

The CI build and publication gates are separate: development validation can run while a publication target is pending, but deployment or release actions remain blocked until their own approval requirements are met.

Read [`docs/rights-and-licensing.md`](docs/rights-and-licensing.md) before changing the rights basis, adding third-party material, or initiating a formal publication. The machine-readable record is [`rights-review.json`](rights-review.json).

## 9. Validation and continuous integration

The GitHub Actions CI workflow validates canonical JSON against its schemas, checks the rights-review manifest, runs the test suite, generates the manuscript and website, and verifies expected outputs. It also checks that a pending publication review does not accidentally authorize a release.

The Pages workflow builds the frontend and deploys it only when the GitHub Pages publication target is approved. Separate manual workflows handle PDF generation and versioned source-repository releases. Their scopes and approval requirements are deliberately distinct.

## 10. Citation and research context

When using DIO-MF data, definitions, or build tooling, cite the specific repository version used. The repository includes [`CITATION.cff`](CITATION.cff) for citation metadata.

The methodology is part of the wider DIO/ODI research corpus and builds on the [DIO/ODI Reference Model](https://github.com/dan-beranek/dio-odi-reference-model) ([Zenodo record](https://doi.org/10.5281/zenodo.24085589)). The broader research context and manifesto are available from the [DIO/ODI research hub](https://danielberanek.cz/manifest-dio/).

## 11. Contributing and changing the source

Changes to methodology definitions should be made in the relevant canonical JSON record and validated against its schema. Changes to generated pages should normally be made in the source data, templates, generator, or site configuration—not in generated output.

For a proposed change:

1. identify the canonical record or build component that owns the information;
2. update the source and its schema or tests where necessary;
3. run validation, tests, and the deterministic build;
4. inspect the generated manuscript or frontend output affected by the change;
5. check whether the change introduces an explicit Rights Review trigger or changes a publication target's scope.

The repository's pull-request template and CI provide additional checks. For publication-specific changes, follow the procedures in `docs/publishing.md`.

---

**Project status:** methodological draft, version 0.1.0. Metric and method catalogue entries remain subject to their individual specification and validation status. The repository does not claim that all listed metrics are operational or empirically validated.
