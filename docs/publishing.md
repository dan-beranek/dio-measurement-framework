# DIO-MF publication and DOI workflows

DIO-MF has two independently publishable artefacts. They may share the same framework version and underlying commit, but they are different records with different publication triggers and different DOIs.

## 1. Versioned source repository

**Artefact:** the GitHub repository snapshot, including canonical JSON, schemas, build tooling, generated Markdown, and frontend source.

**Publication sequence:**

1. Finalize the repository's `.zenodo.json` metadata. The title, description, creator details, license, and keywords must meet the established DIO/ODI metadata standard. Keywords are selected through the Reference Model registry, not added ad hoc.
2. Enable the repository in Zenodo's GitHub integration.
3. Run the GitHub Actions workflow **Publish versioned source repository release** with the intended tag (for example, `v0.1.0`).
4. Zenodo archives the tagged source snapshot and assigns its software-record DOI. The first archive also establishes the concept DOI for the repository's release series.

The source-repository release does **not** require a preprint DOI.

## 2. Methodological preprint

**Artefact:** the rendered DIO-MF PDF, accompanied by the relevant machine-readable source data and supplementary materials.

**Publication sequence:**

1. Build the paper and PDF from the approved canonical JSON state.
2. Review the PDF, equations, legends, metric descriptions, references, and supporting files.
3. Create and publish a separate Zenodo deposit for the preprint and its supplementary materials.
4. Zenodo assigns the preprint its own publication DOI and concept DOI.

The preprint deposit does **not** require a GitHub Release. It is not created automatically by the source-repository archival workflow.

## Recommended ordering

If the paper should cite the archived software version, publish the source-repository snapshot first, record its DOI in the paper's software/reference metadata, then render and publish the preprint. This is a citation-order preference, not a technical dependency.

There is no circular DOI dependency:

- GitHub Release → Zenodo software snapshot DOI.
- Zenodo preprint deposit publication → preprint DOI.

Each record may cite or relate to the other once both exist. Neither DOI is a prerequisite for creating the other.

## Current state

Both publication tracks are intentionally disabled while the methodology, metadata, keyword selection, and preprint content are being prepared. No release or Zenodo deposit is created by the build and validation workflows.
