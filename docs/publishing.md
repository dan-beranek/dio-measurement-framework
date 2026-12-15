# DIO-MF publication and DOI workflows

DIO-MF uses a web-first publication model with two complementary HTML views for each released version. The **structured overview** is generated from canonical JSON and is designed for fast orientation and inspection of metric specifications. The **full-text manuscript** is an editorially prepared scholarly text, rendered separately from its Markdown source. PDF and LaTeX are exports of that same full-text source.

Every formal publication passes through the Rights and Licensing Review. The website, source repository release, and Zenodo deposit remain separate publication targets.

## 0. Rights and licensing review

Before publishing the website or a separate source/preprint record, review `rights-review.json` and follow `docs/rights-and-licensing.md`.

The review records a deliberate choice for each content group and publication target. Ordinary changes within an approved rights profile—including new authored text, metrics, methods, HTML, and CSS—do not trigger a new review. A new review is required only when an explicit rights-review trigger or publication-scope change occurs.

For the generated website, run:

    python scripts/check_rights_review.py --target github-pages --require-approved

For a separate Zenodo preprint deposit, run:

    python scripts/check_rights_review.py --target zenodo-preprint --require-approved

## 1. Web-first preprints

Each released version exposes two complementary pages:

- **Structured overview:** `https://method.danielberanek.cz/publications/{slug}/{version}/`
- **Full-text manuscript:** `https://method.danielberanek.cz/publications/{slug}/{version}/full-text/`

The Publications catalogue links to both views. The structured overview is generated from canonical framework, metric, method, and reference records. It provides a compact, navigable account of the methodology and its inspectable specifications. The full-text manuscript is maintained as editorial Markdown and contains the complete argument, methodological discussion, examples, references, and appendices.

The publication registry is `data/publications.json`; each record points to a manifest under `data/`. The manifest identifies both views and the full-text source file. Both pages share one publication version, publication date, and scholarly identity, but their different roles and sources are explicit.

The build creates review previews for both views under `build/previews/publications/`. Pages are copied into the public frontend only when both `document_status` and `release_status` are explicitly set to `released`. Unreleased records remain visible in the Publications catalogue with their current status, but do not expose public article URLs.

To add another publication record, create its manifest in `data/` and register it in `data/publications.json`. The registry rejects duplicate IDs, duplicate manifests, duplicate publication paths, and an ambiguous primary record.

## 2. Optional PDF export

The build preserves an exact copy of the registered manuscript as `build/full-text-source.md`. It also creates `build/full-text.md`, a deterministic presentation-prepared version that converts inline TeX expressions stored as code spans into math delimiters. This prepared Markdown is the identical input used by the full-text HTML renderer, Pandoc PDF generation, and standalone LaTeX export. The **Build DIO-MF full-text PDF and LaTeX** workflow runs on pushes to `publication/**` branches, pull requests targeting `main`, or manual dispatch. It uses Pandoc and XeLaTeX to produce the PDF and Pandoc to export the corresponding `.tex` source.

The PDF, `.tex`, exact editorial source, prepared Markdown, and validated publisher metadata bundle are collected as a GitHub Actions artifact for review. They are not copied to the public website automatically. The public full-text HTML remains available independently of the downloadable PDF.

The reusable workflow accepts a `publication_id` input from `data/publications.json`. It selects the corresponding manifest, builds that record's manuscript, and derives the PDF name, title, authors, language, keyword profile, and PDF validation rules from the manifest. When no ID is supplied, the primary publication is selected. This allows multiple scholarly papers to share the same build workflow without hard-coded titles or artifact filenames.

## 3. Versioned source repository

**Artefact:** the GitHub repository snapshot, including canonical JSON, schemas, build tooling, generated Markdown, and frontend source.

**Publication sequence:**

Before the release, maintain the root-level `codemeta.json` as the CodeMeta 4.0 JSON-LD description of the research-software source repository. It is not metadata for the scholarly preprint or PDF. Add or update `softwareVersion` only when the corresponding source tag is fixed; do not copy the preprint's version number. Keep the `license` property absent until the software reuse-license decision is complete. The CodeMeta record has an approved CC BY 4.0 profile limited to its original protectable description and selection/arrangement; this does not license the underlying software. It is required by the `github-release` target only.

1. Finalize the repository's `.zenodo.json` metadata. The title, description, creator details, and keywords must meet the established DIO/ODI metadata standard. Keywords are selected through the Reference Model registry, not added ad hoc.
2. Complete and approve the `github-release` rights review.
3. Enable the repository in Zenodo's GitHub integration.
4. Run the GitHub Actions workflow **Publish versioned source repository release** with the intended tag (for example, `v0.2.0`). The workflow checks the review approval before creating a release.
5. Zenodo archives the tagged source snapshot and assigns its software-record DOI. The first archive also establishes the concept DOI for the repository's release series.

The source-repository release does **not** require a preprint DOI.

## 4. Separate Zenodo preprint deposit

The publication manifest is the canonical source for author identity. Each author entry must include a record-specific `affiliation`; the build exports it into the publisher metadata bundle, and the full-text manuscript displays it in the first-page front matter. The Zenodo adapter maps it to the creator's `affiliation` field. The PDF validation step checks that each declared affiliation is present on the first page.


**Artefact:** a Zenodo record for the web-first preprint and its supplementary source material. The PDF may be attached as an optional convenience format.

**Publication sequence:**

1. Release the corresponding web preprint and review its rendered HTML.
2. Export a PDF only when a downloadable document is useful.
3. Complete and approve the `zenodo-preprint` rights review, then run the gate command above.
4. Run the Zenodo publisher workflow with the registered `publication_id`; review the private draft and publish it with explicit approval, selecting the license recorded in the approved review.
5. Zenodo assigns the preprint its own publication DOI and concept DOI. Add the DOI to the publication manifest and rebuild the website so the web record exposes the identifier.

The Zenodo deposit does **not** require a GitHub Release. It remains a separate controlled API workflow; the PDF build alone never publishes a deposit.

## 5. Zenodo and Figshare deposit workflows

The central runner in [api-integr-runner](https://github.com/dan-beranek/api-integr-runner) consumes the metadata bundle produced by the DIO-MF build. A publisher workflow is selected by the registered `publication_id`; the author does not re-enter title, abstract, authors, references, keywords, DOI relations, or PDF filename.

**Zenodo** supports the full controlled lifecycle: create a private draft, update an existing draft with the rebuilt PDF and metadata, then publish only after the draft has been reviewed and the workflow receives explicit `confirm_publish=true`. Each operation checks the manifest-derived metadata and the uploaded PDF. The workflow never chooses an existing record ID implicitly.

**Figshare** currently uses the V3 item-type API. It creates a private preprint item, writes the complete author and keyword list, uploads the PDF in verified parts, and reads the item and file metadata back. Related Materials linkouts are limited to five; the full bibliography remains in the description. The V3 documentation does not currently document an item-publish endpoint. The adapter therefore does not call the legacy V2 article-publish route on a V3 item. The last publication transition remains a manual action in Figshare until a compatible V3 API operation is documented and verified.

Both workflows rebuild the selected publication before creating or updating a draft. They use the manifest's keyword profile to resolve the ordered C0–C6 sequence from the pinned, approved DIO/ODI Reference Model keyword registry. No publisher-specific ten-keyword list is maintained. Each publication manifest maps providers to independent Rights Review target IDs; the build checks the target selected for the requested deposit provider. An approval for Zenodo is not implicitly reused for Figshare or for another paper. Existing public records are not modified unless an operator explicitly supplies an existing draft ID to an update operation.

For DIO-MF 0.1.0, `zenodo-preprint` is approved. The separate `figshare-preprint` target remains pending explicit approval, so the Figshare workflow is deliberately blocked before creating or uploading a new V3 draft until that target is approved in `rights-review.json`. This is a rights-scope checkpoint, not a technical failure of the Figshare uploader. A new paper needs its own declared target and rights approval before deposit.

## Recommended ordering

If the paper should cite the archived software version, publish the source-repository snapshot first, record its DOI in the paper's software/reference metadata, then release the web preprint and create its Zenodo record. This is a citation-order preference, not a technical dependency.

There is no circular DOI dependency:

- GitHub Release → Zenodo software snapshot DOI.
- Web-first preprint → optional Zenodo preprint DOI.
- Optional PDF export → downloadable representation of the same preprint content.

Each record may cite or relate to the other once both exist. Neither DOI is a prerequisite for creating the other.

## Current state

The DIO-MF v0.1.0 web-first preprint was released on 2026-12-12 with two linked views: the [structured overview](https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/) and the [complete full-text manuscript](https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/full-text/). The former is generated from canonical JSON; the latter is rendered from editorial Revision 10 Markdown. The PDF and standalone LaTeX exports are generated separately from that same full-text source. The separate PDF-only Zenodo preprint was subsequently published on 2026-12-13 under DOI [10.5281/zenodo.25141904](https://doi.org/10.5281/zenodo.25141904), with CC BY 4.0 applying to the scholarly preprint and its full-text representations.

The source repository has previously been released as software version `v0.1.0`. A GitHub Release named [DIO Measurement Framework v0.1.0](https://github.com/dan-beranek/dio-measurement-framework/releases/tag/v0.1.0) was published on 2026-12-08. Its tag points to commit `03f20fe5c7134b239a028db68aa83cc9f251b4b9`, predates the current rights-profile-v2 review gate, and has no attached GitHub release assets. The corresponding software archive was also deposited to Zenodo, but the author subsequently deleted that Zenodo record while resolving the software licensing decision. Zenodo API queries made on 2026-12-12 did not find a currently available record. This absence must not be interpreted as evidence that no earlier deposit existed; no currently active Zenodo software record or DOI has been verified for citation.

The next versioned source-repository release is therefore planned as `v0.2.0`, not a reuse of `v0.1.0`. The workflow currently defaults to `v0.2.0`. The `github-release` target remains pending until the preprint build-tooling profile and the target itself have been explicitly reviewed and approved.

The web-first methodological preprint follows a separate versioning and publication track. Its current publication version is `0.1.0`; that number identifies the scholarly preprint and its HTML/PDF representations, not the software repository. The PDF-only Zenodo record `10.5281/zenodo.25141904` is the published archival record for the same scholarly work, not a separate paper version. The record retains eight bibliographic `cites` identifiers, the existing `isDerivedFrom` link to Reference Model v0.9.0, the project-homepage `isDocumentedBy` link, and the repository `isSupplementedBy` link. The two versioned web views are additionally registered: the full-text HTML as `isIdenticalTo`, and the structured overview as `isSupplementedBy`. A future software release such as `v0.2.0` does not change the preprint version. The `zenodo-preprint` target is complete for version 0.1.0. The `github-release` source-repository archive remains a separate, pending target.
