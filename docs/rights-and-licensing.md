# Rights and Licensing Review

## Purpose

DIO-MF uses a deliberate rights and licensing checkpoint in its publication workflow. The checkpoint protects the legal and publication conditions under which the project is released. It is not a content-change approval queue and must not interrupt ordinary development.

The governing principle is:

> Review the rights and publication scope, not every revision of material already covered by that scope.

The repository does not declare one global license. Each asset category has its own rights basis and licensing decision; a decision for one category does not automatically apply to another. In particular, licensing the CodeMeta metadata record does not license the software source code.

## What the review covers

The review is organized around stable categories rather than individual file revisions:

- **Methodology specification:** canonical JSON, metric and method records, schemas, and generated catalogues.
- **Documentation and research text:** README, research documentation, release notes, and publishing guidance.
- **Software and build system:** generator, tests, CI and GitHub Pages workflows, dependencies, repository configuration, release automation, and authored frontend presentation. This category currently remains `no-license-asserted`; no project-wide license is inferred from licenses assigned to documentation or metadata.
- **Preprint build tooling:** the separate PDF-rendering workflow and its external toolchain. This category is included in source-release and Zenodo-preprint review, but excluded from the generated GitHub Pages scope.
- **Publication metadata:** citation metadata, repository archival metadata, and the custom-domain declaration.
- **Software description metadata:** the root-level `codemeta.json` record describing the research-software source repository. CC BY 4.0 applies to its original protectable description and selection/arrangement only, not to the underlying software. It is included in the versioned software-release review, but excluded from the scholarly preprint/PDF metadata scope. The CodeMeta `license` property is intentionally omitted because it describes the software's license, which remains a separate decision.
- **Archived initial drafts:** historical architecture, observation-model, metric-catalogue, and CMPA drafts. These are included in a versioned source release, but not in the generated frontend or the preprint scope.

Each publication target declares which categories it includes. The current targets are GitHub Pages, a versioned GitHub Release, a separate Zenodo preprint deposit, and a separate Figshare preprint deposit. Approval of one target does not approve another. The DIO-MF 0.1.0 Zenodo target is approved; the corresponding Figshare target is intentionally pending explicit approval. The PDF-only rendering toolchain is scoped separately so that dependencies used exclusively by the preprint workflow do not block the Pages publication target.

## Changes covered by an existing review

An approved rights profile continues to cover ordinary revisions within its declared category. These changes do not, by themselves, require a new Rights Review:

- new or revised original text, definitions, metric records, methods, schemas, and research descriptions;
- changes to the generated HTML, CSS, navigation, templates, and other authored frontend assets;
- refactoring, tests, build scripts, repository configuration, and routine workflow maintenance;
- generated output changes resulting from the above;
- adding or updating ordinary citations and links where external material is referenced rather than reproduced.

In particular, changing public CSS or frontend assets is not a legal review trigger. A content or implementation diff is not evidence that the underlying rights, license, confidentiality status, or publication permission has changed.

## Explicit re-review triggers

A new review is required when the rights basis or publication permission may materially change. The trigger is intentionally narrow and should be declared when one of the following occurs:

- externally authored text, images, datasets, code, or other third-party material is added to the repository or reproduced in a public output;
- a new external dependency or component is introduced into the build or public runtime, or an existing component's license or terms of use materially change;
- a new contributor, co-author, rightsholder, or other party with rights in the material is introduced;
- the license decision, rights basis, or permissions change;
- confidential, restricted, or otherwise non-public information is introduced;
- the publication target or the set of material included in that target changes.

A citation, link, or bibliographic reference alone is not imported third-party material. The trigger concerns material that is copied, incorporated, bundled, distributed, or otherwise included in the published work.

When a trigger occurs, set the relevant asset's `review.review_trigger` to the corresponding value and its review status to `pending` or `hold`. Add the material, dependency, or rightsholder to that asset's `review.external_materials` inventory where applicable, including its source, use, license, and distribution mode. Record the reason in the review notes. The inventory is part of the rights profile, so adding or changing an item automatically changes the profile digest. The relevant publication target will remain on HOLD until the trigger has been reviewed, cleared, and the profile approval updated.

The PR template provides a lightweight declaration for routine changes versus changes that introduce one of these triggers. The process relies on an explicit provenance declaration; it does not attempt to infer legal risk from arbitrary text diffs or CSS changes.

## Stable rights profiles and fingerprints

The machine-readable record uses `review_model: rights-profile-v2`.

Two kinds of fingerprints are maintained:

1. **Content snapshot digests** — SHA-256 of the current files in a category and the current content included in a publication target. These are informational and audit-only. They record what the repository contains at a point in time and do not invalidate approval when ordinary authored content changes.
2. **Rights profile digests** — SHA-256 of the category's declared paths and rights conditions: confidentiality, third-party-rights status, rights basis, licensing decision, license identifier and notes, and explicit re-review trigger. This is the approval fingerprint.

Each category's rights profile includes its explicit `external_materials` inventory. Use an empty array when the category contains no third-party material or external dependencies. A source that is only cited or linked is not an imported component; material that is reproduced, bundled, or loaded at runtime is recorded with its applicable terms.

The publication target approval digest is derived from the target identity, its declared purpose, included category IDs, and their rights profile digests. It is not derived from every byte of the public website.

Consequently, a CSS edit, a new original paragraph, a revised metric equation, or a generated HTML change updates the content snapshot but leaves the approved rights profile unchanged. A change to the reviewed rights conditions, an explicit re-review trigger, or a publication target's included categories changes the relevant profile and returns the target to HOLD.

To inspect both sets of fingerprints:

    python scripts/check_rights_review.py --print-digests

To validate the manifest and schema:

    python scripts/check_rights_review.py --validate-only

After a triggered review is completed, clear the trigger to `none`, set the review status to `approved`, confirm confidentiality and third-party rights, record the reviewer and timestamp, update `approved_content_digest` to the current content snapshot for audit, and update `approved_scope_digest` using the current rights profile digest. Only the scope digest is compared by the publication gate.

A publication target is approved separately. After reviewing its purpose and included rights profiles, set its status to `approved`, record the reviewer and timestamp, update `approved_content_digest` to the current target content snapshot for audit, and update `approved_scope_digest` using the current publication target profile digest.

## Publication behavior

- CI validates the manifest and builds the project regardless of whether a publication target is pending.
- GitHub Pages builds on ordinary changes. Deployment is skipped only when the target or one of its required rights profiles is pending, held, or inconsistent.
- GitHub Release creation stops unless its target review and all included rights profiles are approved.
- The Zenodo preprint workflow is manual; run the Zenodo target check before uploading or publishing the deposit, then explicitly select the approved license in Zenodo. Do not rely on Zenodo's default license selection.
- The Figshare V3 preprint workflow uses its own target. A pending Figshare target blocks creation/upload; the Zenodo approval is not reused as a substitute.

A pending publication decision must not turn a routine development or pull-request validation into a failed build. The publication gate and the development test suite are separate controls.

## Important scope limitation

The GitHub repository is public. This review gate controls formal publication actions performed by the repository workflows; it does not make the repository private, hide files already committed to its public history, or revoke copies and rights already granted. Content that must remain confidential or qualify as a trade secret must not be committed to this public repository.

## Review record

The machine-readable review record is `rights-review.json`; its structure is validated by `schemas/rights-review.schema.json`. The process is intended to be reused across DIO/ODI publication pipelines so that rights and publication decisions remain explicit and traceable without imposing a new review on every ordinary revision.
