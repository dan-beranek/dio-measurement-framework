# Response to Sol red-team review — Revision 5

**Disposition:** the terminology correction and missing-mapping regression are implemented. The executable package is committed to the public repository; its source archive is pinned to the immutable commit recorded below.

## 1. Corrected diagnostic semantics

Renamed the diagnosis to `CMPA-DIAG-DE-ERQ-TOP-CANDIDATE-RELEVANCE-MISMATCH` and rule to `CMPA-RULE-06-TOP-CANDIDATE-RELEVANCE-MISMATCH`.

The DE candidate with the highest probability maps explicitly to the ERQ first-ranked representation. Those rank orders agree; no rank discordance exists. The mismatch is between the system-preferred candidate and the judged relevance of its mapped representation for the declared query. The rule evaluates (1) the unique top candidate, (2) its explicit candidate-hypothesis-to-representation mapping, (3) the representation's presence in ERQ results, and (4) its adjudicated relevance judgement. DE entropy is emitted as a descriptive summary only and is not used to decide the diagnosis. A lower-probability relevant candidate is included as context, not as a decision criterion.

## 2. Missing-mapping regression

Added `DIO-MF-CMPA-Case-002-unmapped-v1.0.0.json`. It preserves the exact DE candidate probabilities, normalized entropy, ERQ ranked representation IDs, relevance judgements, SCI/DE/ERQ outputs and query-specific retrieval result. It removes only the candidate-side `ASG-B-CURRENT.representation_id` mapping. The reverse `REP-B-CURRENT.assignment_hypothesis_id` pointer remains deliberately, so the test verifies that the rule does not reconstruct the missing forward mapping from an inverse edge. Expected outcome: `top_candidate_relevance_mismatch = unresolved`.

The regression runner checks that only this mapping edge changes and that the metric results and ranked list remain identical.

## 3. Complete golden-record comparison

Default script execution compares the complete ordered diagnostic-record arrays for positive, negative and missing-mapping scenarios against the packaged golden JSON, including every `evidence_refs`, linked identifier, mapping disposition, rule ID, interpretation, unresolved reason and non-inference field. The new missing-mapping record is checked in full, not only by its status.

Exact command, from the package directory:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.0.py
```

Only the Python standard library is required.

## 4. Public archive

The source package is stored at [https://github.com/dan-beranek/dio-measurement-framework/tree/14c145c12fe24b9ecf0be21e6b7e2db707956ff2/demonstrations/cmpa-case-002/v1.0.0/](https://github.com/dan-beranek/dio-measurement-framework/tree/14c145c12fe24b9ecf0be21e6b7e2db707956ff2/demonstrations/cmpa-case-002/v1.0.0/) in the public DIO-MF repository (commit `14c145c12fe24b9ecf0be21e6b7e2db707956ff2`). The repository directory contains the three fixtures, reproducer, complete golden output, SHA-256 manifest, README and ZIP. This is an immutable repository archive, not a formal GitHub Release or the preprint publication. The PDF/Zenodo publication gates remain separate.

## 5. Remaining limitations

The example is synthetic. It does not validate the twelve metrics empirically, establish probability calibration, inter-analyst reliability, predictive validity, causal effect, or CMPA superiority over expert inspection. The author still needs independent re-review and explicit approval before preprint release. No website deployment, preprint release, Zenodo deposit, or DOI assignment is implied by archiving this executable package.