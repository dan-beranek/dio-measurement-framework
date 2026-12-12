# Response to red-team review — Revision 6

**Disposition:** the two requested blockers are addressed in manuscript Revision 7 and CMPA demonstration package 1.0.1. The earlier 1.0.0 archive is retained unchanged.

## 1. Assignment validity is independent of assertion validity

Removed both assignment-level `valid_from` and `valid_to` from `ASG-A-OLD` in the positive, negative, and missing-mapping fixtures. The two North Research Institute assertions retain their own validity interval, 2022-01-01 through 2024-12-31. The mapping of `REP-A-OLD` to confirmed referent hypothesis `REF-A` remains supported by `EV-A-INDEPENDENT-ANCHOR`.

Added `validate_temporal_identity_separation(case)` to the reproducer. It executes against all three fixtures and checks that:
- `ASG-A-OLD` remains confirmed and assigned to `REF-A`, with no copied assignment-level expiry;
- `REP-A-OLD` still points to `ASG-A-OLD`;
- the North affiliation assertions expire before the declared query date, 2025-02-01;
- the current South University query is supported by `REP-A-CURRENT`, not by the expired North affiliation;
- `recorded_at = 2025-02-02T10:00:00Z` is later than the query context and is treated as retrospective adjudication metadata, not as information supplied to the retrieval system at query time.

The test is a regression for the separation of assignment, assertion, and recording time. It does not infer a live resolver's knowledge from a later adjudication record.

## 2. Appendix A Markdown formatting

Moved all canonical equation strings outside Markdown tables. The summary table now contains only metric identifiers, names, and plain-text descriptions. LCD's `|E_C|` and ERQ's `|Q|` therefore cannot be interpreted as column delimiters; the canonical equation text is retained.

## 3. Package version and reproducibility

Created patch package **DIO-MF CMPA Demonstration 1.0.1**. The original 1.0.0 archive is not rewritten. Version 1.0.1 includes the three corrected fixtures, revised reproducer, complete regenerated expected diagnostics, SHA-256 manifest, deterministic ZIP, README, this response, and manuscript Revision 7.

The maintainer procedure is:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py --write-expected
python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py
python build_DIO-MF-CMPA-Demonstration-v1.0.1.py
```

The first command is a deliberate golden-file regeneration step and must not be used as routine verification. The second command compares the reproduced diagnostic output against the committed golden file. The third rebuilds the SHA-256 manifest and deterministic ZIP.

## 4. Interpretation boundary

The synthetic example demonstrates that an expired assertion does not mechanically expire the representation-to-referent mapping and that the mapping remains separately inspectable. It does not validate the metrics empirically, establish probability calibration or causal effect, or show that CMPA is superior to expert inspection. Revision 7 is proposed for independent review; it is not an empirically validated methodology.
