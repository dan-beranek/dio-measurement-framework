# DIO-MF CMPA synthetic demonstration v1.0.1

This is a fixed, reproducible protocol demonstration. All data are synthetic. Version 1.0.1 corrects the separation between representation-to-referent assignment validity and the validity intervals of claims contained in a representation. Version 1.0.0 remains unchanged as the earlier archive.

**Repository directory:** [DIO-MF CMPA Demonstration 1.0.1](https://github.com/dan-beranek/dio-measurement-framework/tree/archive%2Fcmpa-case-002-v1.0.0-revision-5/demonstrations/cmpa-case-002/v1.0.1/)

## Run the reproduction

From this directory:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py
```

The command reads all three fixtures and the committed golden expected-output JSON. It reproduces metric outputs and eight structured diagnostic records per scenario, then compares the complete ordered diagnostic-record arrays, including evidence references. It also runs the temporal identity-separation regression for the positive, negative, and missing-mapping fixtures. Only the Python standard library is required.

The optional maintainer command `python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py --write-expected` intentionally regenerates the expected-output file after a deliberate protocol or fixture change. It is not the routine verification command.

## Temporal identity-separation regression

In all three fixtures:
- `ASG-A-OLD` remains confirmed and assigned to `REF-A` through its independent anchor evidence;
- its assignment record contains no `valid_from` or `valid_to`, because the fixture does not establish a time-bounded assignment;
- the structural and narrative North Research Institute assertions retain their own interval, 2022-01-01 through 2024-12-31;
- the declared current-affiliation query is evaluated as of 2025-02-01, after those assertions expire;
- `REP-A-CURRENT` supplies the current South University assertion for the same referent, while the expired North assertion in `REP-A-OLD` is not treated as current evidence.

The assignment record's `recorded_at` timestamp is 2025-02-02T10:00:00Z, one day after the query context. It is retrospective adjudication metadata; the fixture does not claim that this record was available to the retrieval system on 2025-02-01. The regression keeps assertion valid time, assignment validity, observation context, and record time distinct.

## DE–ERQ diagnostic

The DE candidate with the highest probability maps to the ERQ first-ranked representation; the rank orders agree. The mismatch is between the system-preferred candidate and the adjudicated query relevance of that representation. DE entropy describes the candidate distribution and does not determine the relevance diagnosis. In the missing-mapping fixture, the top-candidate relevance diagnostic is unresolved because the forward candidate-to-representation mapping is absent, even though the inverse pointer remains.

## Rebuild package artifacts

To intentionally regenerate the golden output and then rebuild the manifest and ZIP:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py --write-expected
python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py
python build_DIO-MF-CMPA-Demonstration-v1.0.1.py
```

The builder creates a SHA-256 manifest of the payload and a deterministic ZIP. The manifest excludes itself and the ZIP from its hash list; the ZIP contains the payload plus the manifest. ZIP entry ordering and timestamps are fixed to make repeated builds deterministic.

## Scope and limitations

The package is a synthetic protocol demonstration. It does not provide empirical validation of the twelve metrics, probability calibration, inter-analyst reliability, predictive validity, causal effects, or CMPA superiority over expert inspection. It demonstrates explicit typed linkage, evidence-sensitive diagnosis, and the temporal separation described above.
