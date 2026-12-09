# DIO-MF AI-assisted editorial pipeline

## Purpose and authority boundary

AI is an editorial instrument, not an autonomous author of record, research validator, rights reviewer, or publisher. The pipeline separates deterministic evidence extraction from model-assisted composition and independent criticism. It does not call a provider, publish a page, create a release, deposit to Zenodo, or assign a DOI.

The canonical JSON records remain the source of truth for methodology definitions, metric and method specifications, references, equations, statuses, and publication state.

## Stages

1. **Deterministic evidence build.** Run \`python scripts/editorial_pipeline.py build-evidence\`. The output under \`build/evidence/\` includes the validated canonical records, source and schema SHA-256 digests, metric statuses and equations, publication-state boundaries, allowed claim classes, and editorial constraints. It is reproducible and contains no model-generated prose.
2. **AI editorial pass.** Supply the evidence package and \`schemas/editorial-draft.schema.json\` to an approved provider adapter. Ask for a substantially edited manuscript, not a mechanical concatenation of JSON fields. Require a structured editorial change log and a claim inventory whose source references resolve to evidence-package files. The model must preserve protected invariants and must not invent empirical results, validation, causality, sample sizes, benchmarks, citations, or operational readiness. Hypotheses must be labelled as hypotheses. It must preserve limitations and unresolved specification questions.
3. **Automated draft validation.** Save the model output as a JSON document conforming to the editorial-draft schema and run:
   \`\`\`sh
   python scripts/editorial_pipeline.py validate-draft \
     --evidence build/evidence/dio-mf-evidence.json \
     --draft editorial/draft.json
   \`\`\`
   The validator checks package binding, exact protected-invariant snapshot, claim classes, source references, and the presence of canonical equation text. It does not establish that prose is true or that citations substantively support a claim.
4. **Independent critical review.** A reviewer other than the named author evaluates argument structure, methods, construct validity, operationalization, equation interpretation, evidence boundaries, omissions, overclaiming, and every listed claim. The reviewer produces a separate JSON artifact conforming to \`schemas/editorial-review.schema.json\`. Every draft claim must receive a supported disposition; unresolved critical or major findings block a passing review. The review is bound to exact evidence and draft digests:
   \`\`\`sh
   python scripts/editorial_pipeline.py validate-review \
     --evidence build/evidence/dio-mf-evidence.json \
     --draft editorial/draft.json \
     --review reviews/critical-review.json
   \`\`\`
5. **Authorial revision and approval.** The author resolves findings, inspects the final manuscript, source map, change log, and review. AI or an independent reviewer cannot approve publication on the author's behalf. Record explicit author approval in the human-controlled release process.
6. **Publication gates.** Only after author approval may the publication manifest be transitioned deliberately to the appropriate ready/released states. The existing Rights Review remains an independent, target-specific gate. The existing Pages, GitHub Release, PDF and Zenodo processes retain their separate scopes. AI cannot change release state, approve Rights Review, create a GitHub Release, publish the page, make a deposit, or assign a DOI.

## Artifact layout

- \`build/evidence/dio-mf-evidence.json\` — disposable deterministic evidence package; regenerate from canonical sources.
- \`editorial/draft.json\` — version-controlled AI manuscript draft, change log, and claim inventory; never overwritten by the deterministic build.
- \`reviews/critical-review.json\` — independent review bound to the exact draft and evidence hashes.
- \`manuscript/\` — author-approved manuscript source, separate from generated evidence and model drafts.
- \`build/site/\` — generated public site, populated only through the existing explicit release state and Rights Review gates.

Do not commit provider secrets, raw credentials, hidden chain-of-thought, or unnecessary personal/client data in these artifacts.

## Provider integration boundary

The current \`api-integr-runner\` is the intended central execution layer, but its README records that the OpenAI adapter and cross-repository task dispatch are not implemented and \`OPENAI_API_KEY\` is awaiting setup. This repository therefore provides provider-neutral input/output contracts and local validators only. No provider call is made by CI.

When the runner is ready, it should accept a narrowly scoped task request containing repository/ref, evidence artifact digest, requested stage, output schema version, and bounded token/budget limits. It should fetch the evidence artifact from an allow-listed repository/ref, call an explicitly enabled adapter, validate the response against the versioned schema, and return a draft artifact plus usage metadata. Provider credentials remain only in the runner's secret store. A separate, explicit operator action should initiate any billable run.

## What is and is not automated

| Capability | Current status |
|---|---|
| Canonical data validation and deterministic build | Implemented |
| Evidence package with source/schema hashes and protected invariants | Implemented in this change |
| AI manuscript generation/editing | Not connected; provider setup required |
| Editorial change log and claim traceability contract | Schema and validation implemented |
| Independent critical-review artifact and claim audit | Schema and validation implemented; reviewer remains human/independent |
| Semantic truth assessment of claim/source support | Human review required; validator checks traceability, not truth |
| Author approval | Human-only |
| Rights Review and release-state transition | Existing independent gates; human-controlled |
| Publication, DOI assignment and archival deposit | Outside AI pipeline; separate existing workflows |

## Security and spend

No credentials are read by this pipeline. No network access or billable provider request is made. Do not pass arbitrary workflow commands, code, secrets, or unbounded external inputs to the central runner. Define retention for prompts and provider responses before enabling live runs.
