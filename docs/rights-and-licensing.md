# Rights and Licensing Review

## Purpose

DIO-MF uses a deliberate rights and licensing checkpoint in its publication workflow. The purpose is not to place every concept, method, or file behind restrictive terms. It is to ensure that the author consciously reviews the contents and intended conditions of each publication before it is released.

The governing principle is:

> No publication target is approved implicitly. Rights, confidentiality, third-party material, and licensing are reviewed before each formal publication.

## What the review covers

The review is organized around content groups rather than requiring a separate decision for every file:

- **Framework specification:** canonical JSON, metric and method records, schemas, and generated catalogues.
- **Documentation and research text:** README, research documentation, release notes, and publishing guidance.
- **Software and build system:** generator, tests, dependencies, GitHub Actions, and repository configuration.
- **Publication metadata:** citation metadata, repository archival metadata, and the custom-domain declaration.
- **Archived initial drafts:** historical architecture, observation-model, metric-catalogue, and CMPA drafts. These are included in a versioned source release, but not in the generated frontend or the preprint scope.

Each publication target declares which content groups it includes. The current targets are GitHub Pages, a versioned GitHub Release, and a separate Zenodo preprint deposit. The target scope is intentional: approving the generated frontend does not approve a source release or a preprint deposit.

## Decisions available

For each content group, the author records:

- whether confidentiality has been reviewed and cleared;
- whether third-party rights have been reviewed and cleared or are not applicable;
- the assessed rights basis: copyrightable expression, database rights, unprotected methods/facts, a mixture, or another basis;
- the licensing decision: **CC BY 4.0**, **all rights reserved**, **no license asserted**, **mixed**, or **other**;
- the reviewer, date, any explanation, and the fingerprint of the reviewed content.

The rights-basis field records the author's preliminary assessment and is not a legal opinion. It makes the distinction between protectable expression or database rights and unprotected methods, ideas, procedures, or facts explicit before a license is selected. These are workflow decisions, not legal conclusions that every element is necessarily protected by copyright. A decision of **no license asserted** does not mean that all content is copyright-free. Conversely, an unprotected mathematical principle or method is not made exclusively protectable by assigning a Creative Commons license to it.

A **mixed** decision requires notes identifying the relevant components and their respective terms. For **other**, record the applicable license identifier.

## Content fingerprints and re-review

The review tool calculates SHA-256 fingerprints for each declared content group and for the content scope of each publication target.

Approval is tied to those fingerprints. A target fingerprint also incorporates the selected asset groups and their recorded confidentiality, third-party-rights, and licensing decisions. If a reviewed file or one of those decisions changes, the relevant fingerprint changes and the publication check returns to a pending state until the changed scope is reviewed and approved again.

To inspect the current fingerprints:

    python scripts/check_rights_review.py --print-digests

After reviewing a content group, record its current fingerprint in the corresponding asset's review.approved_digest field, set the review status to approved, clear the confidentiality and third-party checks, choose a licensing decision, and record the reviewer and timestamp. Then record the publication target fingerprint in targets.approved_digest, approve that target, and record the target reviewer and timestamp.

To check a target locally:

    python scripts/check_rights_review.py --target github-pages
    python scripts/check_rights_review.py --target github-release --require-approved
    python scripts/check_rights_review.py --target zenodo-preprint --require-approved

## Publication behavior

- Internal validation and local generation remain available while a review is pending.
- GitHub Pages deployment is skipped unless its target review and all required content-group reviews are approved.
- GitHub Release creation stops unless its target review is approved.
- The Zenodo preprint workflow is manual; run the Zenodo target check before uploading or publishing the deposit, then explicitly select the approved license in Zenodo. Do not rely on Zenodo's default license selection.

## Important scope limitation

The GitHub repository is public. This review gate controls formal publication actions performed by the repository workflows; it does not make the repository private, hide files already committed to its public history, or revoke copies and rights already granted. Content that must remain confidential or qualify as a trade secret must not be committed to this public repository.

## Review record

The machine-readable review record is rights-review.json; its structure is validated by schemas/rights-review.schema.json. The same checkpoint should be adopted by other DIO/ODI publication pipelines so that publication decisions are explicit and traceable across the corpus.
