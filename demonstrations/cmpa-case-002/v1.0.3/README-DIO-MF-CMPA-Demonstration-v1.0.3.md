# DIO-MF CMPA synthetic demonstration v1.0.3

This is a fixed, reproducible protocol demonstration. All data are synthetic. Version 1.0.3 removes unsupported assignment-level time bounds from all four A assignments in each fixture: the old profile, both source-lineage copies, and the current profile. Claim-level valid-time intervals remain on the assertions themselves.

**Repository path:** `demonstrations/cmpa-case-002/v1.0.3/`

## Run the reproduction

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.3.py
```

The command reads all three fixtures and the committed golden expected-output JSON. It reproduces metric outputs and eight structured diagnostic records per scenario, compares the complete ordered diagnostic-record arrays, and executes the temporal identity-separation regression against the positive, negative, and missing-mapping fixtures. Only the Python standard library is required.

The optional maintainer command `python reproduce_DIO-MF-CMPA-Case-002-v1.0.3.py --write-expected` intentionally regenerates the expected-output file after a deliberate protocol or fixture change. It is not the routine verification command.

## Assignment and assertion time separation

For `ASG-A-OLD`, `ASG-A-COPY-1`, `ASG-A-COPY-2`, and `ASG-A-CURRENT`, the fixtures do not assert an assignment-level `valid_from` or `valid_to`. The available evidence does not independently establish a time-bounded representation-to-referent mapping:
- the old and current A assignments rely on the independent synthetic identity anchor;
- the two copies remain candidate assignments based on source-lineage derivation only;
- historical North Research Institute and current South University intervals remain on their respective assertion records.

The query is evaluated as of 2025-02-01. The old North affiliation claims expired by then, while the South University claims on `REP-A-CURRENT` are valid. The two B affiliation assertions retain `valid_from: 2022-01-01` and no `valid_to`; that date describes the asserted affiliation, not the start of the B identity assignment. The independent B anchor supports referent distinction only. Assignment `valid_from` / `valid_to` are therefore absent for ASG-B-CURRENT in all three scenarios. The assignment records' `recorded_at` values (2025-02-02T10:00:00Z) are later retrospective adjudication metadata, not information supplied to the retrieval system at query time.

## DE–ERQ diagnostic

The DE candidate with the highest probability maps to the ERQ first-ranked representation; the rank orders agree. The mismatch is between the system-preferred candidate and the adjudicated query relevance of that representation. DE entropy describes the candidate distribution and does not determine the relevance diagnosis. In the missing-mapping fixture, the top-candidate relevance diagnostic is unresolved because the forward candidate-to-representation mapping is absent, even though the inverse pointer remains.

## Scope and limitations

The package is a synthetic protocol demonstration. It does not provide empirical validation of the twelve metrics, probability calibration, inter-analyst reliability, predictive validity, causal effects, or CMPA superiority over expert inspection. It demonstrates explicit typed linkage, evidence-sensitive diagnosis, and the temporal separation described above.
