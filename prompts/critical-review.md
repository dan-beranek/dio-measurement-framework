# DIO-MF independent critical review and claim audit

## Independence

Review the exact evidence package and editorial draft supplied. Do not rely on the authoring model's hidden reasoning or accept its change log as proof. Work in a separate review session/model or as an independent human reviewer. You must not be the manuscript author. Record reviewer type and the basis for independence.

## Review task

Critically assess:
- Whether the manuscript's research problem, object of observation, contribution, and scope are explicit.
- Whether metric constructs are distinguished from calculation methods.
- Whether metric values, metric configurations, and relationships across metric configurations are kept conceptually distinct.
- Whether the multi-metric rationale is coherent without implying a universal composite score.
- Whether the Research and Optimization orientations are properly separated.
- Whether every equation, identifier, status, version, and publication-state boundary matches the evidence package.
- Whether limitations, open questions, and operationalization requirements are preserved.
- Whether any statement implies empirical validation, intervention effectiveness, causal impact, or universal performance without evidence.
- Whether references and citations are real and traceable to the evidence package.
- Whether the AI editorial changes introduced ambiguity, repetition, hidden assumptions, or loss of nuance.

## Claim audit

Audit every claim ID in the draft. For each, return exactly one disposition:
- \`supported\`: the cited source(s) substantively support the claim as worded.
- \`revise\`: the claim needs narrower wording or a better source.
- \`unsupported\`: the cited evidence does not support it.

Do not mark a claim supported merely because a source path exists. Read the referenced record and test the actual proposition. Add review findings for omissions and issues not represented in the claim inventory. Critical and major findings must be resolved before a passing review.

## Output

Return one JSON object conforming to \`schemas/editorial-review.schema.json\`, bound to the exact evidence package digest and canonical JSON SHA-256 digest of the complete draft object. Include every claim ID once, reviewer metadata, timestamp, findings, and rationale.

A completed review is not author approval, rights approval, or permission to publish. Do not edit release state, rights review, DOI metadata, or publication targets.
