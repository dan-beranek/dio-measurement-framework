# DIO-MF CMPA synthetic demonstration v1.0.0

This package is a fixed, reproducible protocol demonstration. All data are synthetic.

**Immutable public archive:** [https://github.com/dan-beranek/dio-measurement-framework/tree/14c145c12fe24b9ecf0be21e6b7e2db707956ff2/demonstrations/cmpa-case-002/v1.0.0/](https://github.com/dan-beranek/dio-measurement-framework/tree/14c145c12fe24b9ecf0be21e6b7e2db707956ff2/demonstrations/cmpa-case-002/v1.0.0/) (commit `14c145c12fe24b9ecf0be21e6b7e2db707956ff2`).

## Run

From the directory containing the fixtures, expected output and script, run this exact command:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.0.py
```

The command reads all three JSON fixtures and the shipped golden expected-output file. It reproduces the pairwise SCI matrix and aggregates, normalized DE, ERQ ranking metrics, and eight structured diagnostic records per scenario. It then compares the complete ordered diagnostic records to the golden output, including every `evidence_refs`, linked identifier, rule ID, interpretation and non-inference field. It exits non-zero on any difference. Only the Python standard library is required.

The optional maintainer command `python reproduce_DIO-MF-CMPA-Case-002-v1.0.0.py --write-expected` intentionally rewrites the golden expected-output file after a protocol change; it is not the verification command and should not be used for routine reproduction.

## DE–ERQ top-candidate relevance mismatch

The DE candidate distribution is over assignment hypotheses. Each hypothesis is explicitly joined to a representation through `assignment_hypothesis_id` and `representation_id`; ERQ then ranks that representation. In this fixture, the 0.95 DE candidate `ASG-B-CURRENT` maps to `REP-B-CURRENT` (ERQ rank 1, relevance 0). The 0.05 candidate `ASG-A-CURRENT` maps to `REP-A-CURRENT` (ERQ rank 2, relevance 1). The DE–ERQ rule emits `supported` in the positive and negative evidence states, but `unresolved` in the missing-mapping regression. The DE candidate with the highest probability maps to the ERQ first-ranked representation; the rank orders agree. The mismatch is between the system-preferred candidate and the judged relevance of that representation for the query. The rule evaluates the unique top candidate, its explicit candidate-to-representation mapping, the representation's presence in ERQ results, and its adjudicated relevance judgement. DE entropy describes the candidate distribution and does not decide the diagnosis; a lower-probability relevant candidate is included as context only.

## Missing-mapping regression

The third fixture preserves the same candidate probabilities, normalized DE, ERQ ranking, relevance judgements, metric values and query-specific ERQ result as the positive fixture. It removes only the candidate-side `ASG-B-CURRENT.representation_id` edge. The reverse `REP-B-CURRENT.assignment_hypothesis_id` pointer remains, deliberately testing that the rule does not infer the missing forward mapping from a reverse link. The expected top-candidate relevance diagnosis is `unresolved`, not `supported`.

## Paired evidence-state contrast

- Positive: `referent_merge = supported`; `ASG-B-CURRENT` is confirmed as `REF-B` with an independent identity anchor.
- Negative: `referent_merge = unresolved`; the anchor is absent and the second fixture explicitly records `ASG-B-CURRENT` as disputed and `HYP-B-UNRESOLVED`.
- Positive and negative: the resolver cluster, embeddings, metric outputs, ranked representation list, relevance judgements, temporal assertions and lineage relations are held constant.
- Missing-mapping regression: all metric scores and ERQ rankings remain identical; only the declared candidate-to-representation mapping edge is absent. The script validates the declared state differences; it does not claim that removing one evidence item mechanically recalculates adjudication.
- Both: source lineage is detected, A's temporal change remains supported, and the DE–ERQ top-candidate relevance mismatch remains supported.

The fixture stipulates that `REF-A` and `REF-B` denote two different fictional people. In real datasets, unequal referent IDs alone are not evidence that they represent distinct people.

## Files and integrity

The demonstration directory contains the positive, negative and missing-mapping fixtures, reproduction script, complete golden expected diagnostics, and this README. The accompanying working-package ZIP additionally contains the Revision 5 paper draft and the red-team response. The manifest provides SHA-256 digests and byte lengths for all payload files other than itself and the ZIP container. Verify the exact files against that manifest.

The package does not establish empirical validity, CMPA superiority over expert inspection, inter-analyst reliability, probability calibration, or operational readiness of the twelve-metric catalogue. It is an executable synthetic example of the stated protocol behavior, not an empirical validation study.