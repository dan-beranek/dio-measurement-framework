# DIO-MF publication and DOI workflows

DIO-MF has two independently publishable artefacts. They may share the same framework version and underlying commit, but they are different records with different publication triggers and different DOIs. Every formal publication also passes through the Rights and Licensing Review.

## 0. Rights and licensing review

Before publishing a frontend, source release, or preprint, review rights-review.json and follow docs/rights-and-licensing.md.

The review is not a blanket decision to protect or open every item. It records a deliberate choice for each content group and publication target. A content group may be released under CC BY 4.0, left without an explicit license, marked all-rights-reserved, or assigned another or mixed regime as appropriate.

The review tool fingerprints the files in each content group. The target fingerprint also includes the selected content groups and their recorded rights, confidentiality, third-party, and licensing decisions. A change to reviewed content or a material review decision invalidates the approval and prevents the affected publication target from passing the gate.

For the preprint, run this check before uploading or publishing the Zenodo deposit:

    python scripts/check_rights_review.py --target zenodo-preprint --require-approved

Zenodo's license selection must be checked explicitly against the approved review decision. Do not rely on the platform's preselected default.

## 1. Versioned source repository

**Artefact:** the GitHub repository snapshot, including canonical JSON, schemas, build tooling, generated Markdown, and frontend source.

**Publication sequence:**

1. Finalize the repository's .zenodo.json metadata. The title, description, creator details, and keywords must meet the established DIO/ODI metadata standard. Keywords are selected through the Reference Model registry, not added ad hoc.
2. Complete and approve the github-release rights review.
3. Enable the repository in Zenodo's GitHub integration.
4. Run the GitHub Actions workflow **Publish versioned source repository release** with the intended tag (for example, v0.2.0). The workflow checks the review approval before creating a release.
5. Zenodo archives the tagged source snapshot and assigns its software-record DOI. The first archive also establishes the concept DOI for the repository's release series.

The source-repository release does **not** require a preprint DOI.

## 2. Methodological preprint

**Artefact:** the rendered DIO-MF PDF, accompanied by the relevant machine-readable source data and supplementary materials.

**Publication sequence:**

1. Build the paper and PDF from the approved canonical JSON state.
2. Review the PDF, equations, legends, metric descriptions, references, and supporting files.
3. Complete and approve the zenodo-preprint rights review, then run the gate command above.
4. Create and publish a separate Zenodo deposit for the preprint and its supplementary materials, selecting the license recorded in the approved review.
5. Zenodo assigns the preprint its own publication DOI and concept DOI.

The preprint deposit does **not** require a GitHub Release. It is not created automatically by the build and PDF-generation workflow.

## Recommended ordering

If the paper should cite the archived software version, publish the source-repository snapshot first, record its DOI in the paper's software/reference metadata, then render and publish the preprint. This is a citation-order preference, not a technical dependency.

There is no circular DOI dependency:

- GitHub Release → Zenodo software snapshot DOI.
- Zenodo preprint deposit publication → preprint DOI.

Each record may cite or relate to the other once both exist. Neither DOI is a prerequisite for creating the other.

## Current state

Both publication tracks remain unpublished while the methodology, metadata, keyword selection, and preprint content are being prepared. Rights review is intentionally pending until the author makes an explicit decision for each publication target. No release or Zenodo deposit is created by the build and validation workflows.
