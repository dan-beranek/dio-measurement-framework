# DIO-MF publication and DOI workflows

DIO-MF uses a web-first publication model. The canonical JSON source generates versioned HTML preprints that are collected under the **Publications** section of the project website. A PDF is an optional export of the same manuscript source; it is not the primary publication format.

Every formal publication passes through the Rights and Licensing Review. The website, source repository release, and Zenodo deposit remain separate publication targets.

## 0. Rights and licensing review

Before publishing the website or a separate source/preprint record, review `rights-review.json` and follow `docs/rights-and-licensing.md`.

The review records a deliberate choice for each content group and publication target. Ordinary changes within an approved rights profile—including new authored text, metrics, methods, HTML, and CSS—do not trigger a new review. A new review is required only when an explicit rights-review trigger or publication-scope change occurs.

For the generated website, run:

    python scripts/check_rights_review.py --target github-pages --require-approved

For a separate Zenodo preprint deposit, run:

    python scripts/check_rights_review.py --target zenodo-preprint --require-approved

## 1. Web-first preprints

**Primary artefact:** a versioned HTML publication at:

    https://method.danielberanek.cz/publications/{slug}/{version}/

**Catalogue:** `/publications/`

The publication registry is `data/publications.json`. It points to one manifest per publication record. Each manifest defines the title, version, status, web slug, optional PDF export, and any separate archive metadata. The publication body is generated from the canonical methodology, metric, method, and reference records; it is not manually maintained as a second copy.

The build always creates a review preview under `build/previews/publications/`. A page is copied into the public frontend only when both `document_status` and `release_status` are explicitly set to `released`. Unreleased records remain visible in the Publications catalogue with their current status, but do not expose a public article URL.

To add another publication record, create its manifest in `data/` and register it in `data/publications.json`. The registry rejects duplicate IDs, duplicate manifests, duplicate publication paths, and an ambiguous primary record.

## 2. Optional PDF export

The PDF is generated from the same manuscript content as the web preprint:

    python scripts/build.py

The manual workflow **Build DIO-MF preprint PDF** exports the manuscript as PDF when needed. The PDF export setting and expected artifact name are recorded in the publication manifest. No PDF is generated or published automatically by the Pages workflow.

## 3. Versioned source repository

**Artefact:** the GitHub repository snapshot, including canonical JSON, schemas, build tooling, generated Markdown, and frontend source.

**Publication sequence:**

1. Finalize the repository's `.zenodo.json` metadata. The title, description, creator details, and keywords must meet the established DIO/ODI metadata standard. Keywords are selected through the Reference Model registry, not added ad hoc.
2. Complete and approve the `github-release` rights review.
3. Enable the repository in Zenodo's GitHub integration.
4. Run the GitHub Actions workflow **Publish versioned source repository release** with the intended tag (for example, `v0.2.0`). The workflow checks the review approval before creating a release.
5. Zenodo archives the tagged source snapshot and assigns its software-record DOI. The first archive also establishes the concept DOI for the repository's release series.

The source-repository release does **not** require a preprint DOI.

## 4. Separate Zenodo preprint deposit

**Artefact:** a Zenodo record for the web-first preprint and its supplementary source material. The PDF may be attached as an optional convenience format.

**Publication sequence:**

1. Release the corresponding web preprint and review its rendered HTML.
2. Export a PDF only when a downloadable document is useful.
3. Complete and approve the `zenodo-preprint` rights review, then run the gate command above.
4. Create and publish a separate Zenodo deposit, selecting the license recorded in the approved review.
5. Zenodo assigns the preprint its own publication DOI and concept DOI. Add the DOI to the publication manifest and rebuild the website so the web record exposes the identifier.

The Zenodo deposit does **not** require a GitHub Release. It is not created automatically by the build or PDF-export workflow.

## Recommended ordering

If the paper should cite the archived software version, publish the source-repository snapshot first, record its DOI in the paper's software/reference metadata, then release the web preprint and create its Zenodo record. This is a citation-order preference, not a technical dependency.

There is no circular DOI dependency:

- GitHub Release → Zenodo software snapshot DOI.
- Web-first preprint → optional Zenodo preprint DOI.
- Optional PDF export → downloadable representation of the same preprint content.

Each record may cite or relate to the other once both exist. Neither DOI is a prerequisite for creating the other.

## Current state

The DIO-MF v0.1.0 web-first preprint was released on 2026-12-12 at https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/. Its HTML page is generated from the canonical framework, metric, method, and reference records. The optional PDF export is a separate convenience artifact; no GitHub Release, source-repository archive, Zenodo preprint deposit, or DOI has been published. Those targets remain disabled until their separate review and publication steps are completed.
