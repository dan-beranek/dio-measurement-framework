# Proposed licensing and asset-group model

**Status: proposal for author review.** This document does not grant a license, approve a Rights Review profile, or change any publication target. The machine-readable publication gate remains authoritative.

## 1. Design principles

DIO-MF should use a small number of stable rights profiles based on the type and purpose of the material, not one profile per version or per file. Versioned copies of the same kind of object should follow the same rule.

A file extension alone is not enough to determine a license. In particular:

- a manuscript, a review response, and an editorial prompt are all authored text, but have different publication roles;
- a JSON fixture is a synthetic research dataset, whereas a Python reproduction script is software;
- a ZIP demonstration package is a container that combines documentation, data, hashes, and code. It should not be treated as a new, homogeneous copyright object;
- factual identifiers, formulas, methods, procedures, and synthetic observations are not made exclusively protectable merely by assigning a license to their original expression, selection, or arrangement.

The existing policy of **no project-wide license** should remain.

## 2. Current coverage gap

The baseline audit at main commit `7440a8ab19cea52dec60bdd7c8813e438b270b7e` covered 116 tracked files. Existing profiles cover the canonical framework data and schemas, core documentation, software/build system, publication metadata, CodeMeta, archived drafts, and PDF build tooling.

The following 48 files are not currently matched by any asset profile:

| File family | Count | Examples |
|---|---:|---|
| Versioned CMPA demonstration packages | 40 | \`demonstrations/cmpa-case-002/v1.0.0/\` through \`v1.0.3/\` |
| Preprint manuscripts and red-team responses | 4 | \`publications/*Revision-*.md\` |
| Editorial prompts | 2 | \`prompts/*.md\` |
| Repository contribution template | 1 | \`.github/PULL_REQUEST_TEMPLATE.md\` |
| Rights-governance record | 1 | \`rights-review.json\` |
| **Total** | **48** | |

The 40 demonstration files recur as the same object types across versions. They should be grouped by type rather than given a separate license decision for each version.

## 3. Proposed stable asset groups

| Proposed group | Path pattern / object family | Recommended treatment | Publication role |
|---|---|---|---|
| **Scholarly and editorial text** | \`publications/DIO-MF-Preprint-Draft-*.md\`; \`publications/DIO-MF-Preprint-Red-Team-Response-*.md\`; historical manuscript and response snapshots under \`demonstrations/**/\`; \`prompts/*.md\` | **CC BY 4.0** for original authored expression and any applicable database rights. This does not claim exclusivity over ideas, review methods, editorial procedures, or facts. | Zenodo preprint: final manuscript only. GitHub Release: all retained revisions, responses, and prompts. |
| **Synthetic demonstration data** | \`demonstrations/**/DIO-MF-CMPA-Case-*.json\`; \`demonstrations/**/DIO-MF-CMPA-Expected-Diagnostics-*.json\`; \`demonstrations/**/DIO-MF-CMPA-Demonstration-SHA256-*.json\` | **CC BY 4.0** for authored schema/selection/arrangement and any applicable database rights. Synthetic facts, values, identifiers, and formulae are not asserted as exclusive property. | GitHub Release; optionally Zenodo as supplementary reproducibility data. |
| **Demonstration documentation** | \`demonstrations/**/README-DIO-MF-CMPA-Demonstration-*.md\` | **CC BY 4.0**, on the same limited-expression basis as research documentation. | GitHub Release; optionally Zenodo with the demonstration package. |
| **Software and build system** | Existing `scripts/**`, `tests/**`, CI/release workflows, plus `demonstrations/**/build_*.py` and `demonstrations/**/reproduce_*.py` | One consistent source-code decision for all original code. Keep **no license asserted** until the author chooses. Recommended permissive default: **MIT**; consider **Apache-2.0** only if an explicit patent grant is desired. | GitHub Release; selected scripts may be included in Zenodo as supplementary reproducibility material. |
| **Composite demonstration archives** | \`demonstrations/**/DIO-MF-CMPA-Demonstration-v*.zip\` | **No independent blanket license.** Treat each archive as a container of the component licenses above. Include a machine-readable per-file license manifest in future rebuilt ZIPs. | GitHub Release; optionally Zenodo as the reproducibility package. |
| **Repository governance** | \`.github/PULL_REQUEST_TEMPLATE.md\`; \`rights-review.json\` | **CC BY 4.0** for original explanatory wording and protectable selection/arrangement; factual review states, identifiers, timestamps, and decisions are not claimed as exclusive. | GitHub Release only; not part of the scholarly preprint. |

### Existing groups to retain

| Existing profile | Current decision | Recommendation |
|---|---|---|
| \`framework-specification\` | Approved, CC BY 4.0 | Retain. It already covers canonical JSON and schemas. |
| \`documentation-and-research-text\` | Approved, CC BY 4.0 | Retain. It already covers README, docs, release notes, and changelog. |
| \`software-and-build-system\` | Approved profile, no license asserted | Retain no-license status until the source-code decision is made. Do not infer a license from documentation or CodeMeta. |
| \`publication-metadata\` | Approved, no license asserted | Retain. It covers factual citation/archive metadata. |
| \`software-description-metadata\` | Approved, CC BY 4.0 | Retain. This applies only to original protectable expression and selection/arrangement in \`codemeta.json\`; it does not license the underlying software. |
| \`archived-initial-drafts\` | Approved, CC BY 4.0 | Retain. |
| \`preprint-build-tooling\` | Pending; \`new_external_dependency\` trigger active | Complete the external-toolchain review before either formal release target can pass. |

## 4. Code license recommendation

There should be one deliberate decision for original software, not an accidental mix of per-folder defaults.

My recommendation is:

1. Keep **no license asserted** until the author explicitly chooses.
2. If the goal is straightforward reuse of the validators, generators, tests, and reproducibility scripts, choose **MIT** for original code.
3. Choose **Apache-2.0** only if the explicit patent grant and additional contributor terms are considered worthwhile.
4. Keep third-party tools and libraries under their own upstream licenses. Do not copy or bundle their source as part of the project license.

This should remain one rights profile, not separate licenses for folders: extend the existing \`software-and-build-system\` profile to include the Python demonstration scripts. The decision should cover \`scripts/\`, \`tests/\`, build workflows, and the demonstration `build_*.py` / `reproduce_*.py` files consistently. It should not be inferred from CC BY 4.0 applied to prose, data, or CodeMeta metadata.

## 5. PDF and Zenodo preprint

The proposed license for the scholarly text and its PDF/LaTeX representations is **CC BY 4.0**, subject to completion of the manuscript rights review and confirmation that no unrecorded third-party material is reproduced.

The Libertinus font files are installed from the upstream release and may be embedded as subsets in the PDF under their font license. The font license does not automatically become the license of the scholarly document. The build toolchain and its dependencies remain separately inventoried in \`preprint-build-tooling\`.

The Zenodo preprint target should require:

- the final scholarly manuscript profile;
- the existing framework specification and documentation profiles already in its scope;
- the preprint build-tooling profile;
- the publication metadata profile.

If the v1.0.3 CMPA demonstration ZIP is included as a supplementary file, the target should additionally require its data, documentation, software, and composite-archive profiles. If it is not deposited, the manuscript may continue to link to the commit-pinned repository artifact, but long-term reproducibility is stronger when the exact demonstration package is preserved with the preprint.

The source-repository Zenodo archive remains a separate software record and must use the source-code licensing decision, not the preprint's CC BY 4.0 decision. Zenodo requires license information and defaults to CC BY 4.0 for ordinary open deposits. Its deposit UI documents support for mixed-license uploads. However, the REST API documents `metadata.license` as a single string that applies to all files in the deposition; the GitHub integration's `.zenodo.json` example likewise uses one `license` value. Do not assume that the automatic GitHub-release integration can represent the proposed per-file mixed-license model.

Therefore:

- never rely on Zenodo's default license selection;
- use the manual mixed-license deposit path only after checking how the UI associates the selected licenses with the uploaded files;
- include a per-file license manifest in the deposit so readers can see which license applies to which component;
- before enabling the GitHub integration for this repository, test its handling of a mixed-license snapshot in Zenodo Sandbox; if it only accepts one license for the entire archive, use a manual deposit or separate records rather than silently applying one license to all files;
- do not create the Zenodo GitHub-archive deposit until every included source-code object has an explicit, reviewed licensing treatment.

See the official [Zenodo guidance on mixed-license deposits](https://help.zenodo.org/docs/deposit/describe-records/licenses/), [REST API license field](https://developers.zenodo.org/), and [GitHub software metadata](https://help.zenodo.org/docs/vcs/describe-software/zenodo-json/).

## 6. Implementation map for the Rights Review manifest

The following proposed path families are intended to group like objects across all versions:

- Manuscripts and editorial records: \`publications/**\` plus the historical manuscript/response snapshots under \`demonstrations/**\`.
- Demonstration data: \`demonstrations/**/DIO-MF-CMPA-Case-*.json\`, \`demonstrations/**/DIO-MF-CMPA-Expected-Diagnostics-*.json\`, and \`demonstrations/**/DIO-MF-CMPA-Demonstration-SHA256-*.json\`.
- Demonstration documentation: \`demonstrations/**/README-DIO-MF-CMPA-Demonstration-*.md\`.
- Demonstration software: extend the existing \`software-and-build-system\` profile to include the versioned \`build_*.py\` and \`reproduce_*.py\` files; do not create a separate license decision for this folder.
- Composite archives: the versioned demonstration ZIP files, with component-level licensing manifests.
- Editorial prompts: \`prompts/*.md\`.
- Governance material: \`.github/PULL_REQUEST_TEMPLATE.md\` and \`rights-review.json\`.

The eventual manifest should give each tracked file exactly one asset profile. The historical response files in the oldest demonstration snapshots use the shorter `DIO-MF-Red-Team-Response-Revision-*.md` prefix; include that pattern explicitly. Overlapping broad globs should be avoided; where a ZIP contains several kinds of objects, its package-level record should describe the composition rather than override the component rules.

For enforcement and reader clarity, use the current [**REUSE Specification 3.3**](https://reuse.software/spec/) model rather than legacy DEP5:

- publish the selected SPDX license texts under `LICENSES/`;
- use a root-level `REUSE.toml` for grouped path annotations where adding headers to every file is undesirable (especially JSON fixtures and historical snapshots);
- use SPDX identifiers such as `CC-BY-4.0`, `MIT`, and `Apache-2.0` consistently;
- treat each ZIP as a composite archive whose manifest lists the component-level licensing information.

REUSE 3.3 supports glob-based `REUSE.toml` annotations, while DEP5 is marked deprecated in the REUSE specification. The source of truth for DIO-MF's legal review should nevertheless remain `rights-review.json`: generate `REUSE.toml` from its approved asset profiles, or add a CI test that proves both inventories agree. Do not invent a license identifier for a group that remains `no-license-asserted`; keep the code-license choice explicit and unresolved until the author decides. Full REUSE compliance should be enabled only once every covered file has a valid, intentional licensing declaration.

## 7. Required control improvement

Add a CI check that enumerates tracked repository files and confirms that every file in the release scope is matched by exactly one Rights Review asset profile. The check should report:

- unclassified files;
- files matched by more than one profile;
- profile paths that match no files.

The current Rights Review validator checks the internal consistency of declared profiles and targets, but it does not enforce complete file coverage. This check is needed before the GitHub Release target can be considered complete.

## 8. Decisions required before approval

- Confirm CC BY 4.0 for scholarly/editorial text and synthetic demonstration data.
- Decide whether original source code remains no-license-asserted or moves to MIT / Apache-2.0.
- Confirm whether the v1.0.3 CMPA ZIP will be included in the Zenodo preprint deposit.
- Confirm CC BY 4.0 for the PDF as the primary document license.
- After those decisions, implement the asset groups in \`rights-review.json\`, record the external toolchain approval, and approve \`github-release\` and \`zenodo-preprint\` independently.

Until those decisions and checks are complete, both formal release targets must remain **pending**.
