# Response to red-team review — Revision 7

**Disposition:** the remaining time-scope, archive-link, and equation-fidelity findings are addressed in manuscript Revision 8 and CMPA demonstration package 1.0.2.

## 1. Assignment time scope for the A representations

Removed assignment-level `valid_from` and `valid_to` from `ASG-A-OLD`, `ASG-A-COPY-1`, `ASG-A-COPY-2`, and `ASG-A-CURRENT` in all three fixtures.

- The old and current A mappings remain confirmed through the independent synthetic identity anchor.
- The two copies remain candidate mappings supported by source-lineage derivation only; the fixture provides no independent evidence that their representation-to-referent mapping itself is time-bounded.
- The North affiliation assertions retain their own interval, 2022-01-01 through 2024-12-31.
- The South University assertions retain their own interval, beginning 2025-01-01.

The reproducer's `validate_temporal_identity_separation` test now checks all four assignments in the positive, negative, and missing-mapping fixtures, their explicit representation pointers, the old-claim expiry, and current-query relevance. It also distinguishes the 2025-02-02 assignment `recorded_at` values from the 2025-02-01 query context.

## 2. Immutable demonstration reference

Replaced the branch-based demonstration URL in the manuscript with a commit-pinned reference to CMPA demonstration 1.0.2:

`https://github.com/dan-beranek/dio-measurement-framework/tree/d9433aa454654435d7691bbc336dab52608b1556/demonstrations/cmpa-case-002/v1.0.2/`

The manuscript is stored outside the demonstration payload, so the document can reference the immutable package commit without creating a self-referential content hash.

## 3. Appendix A equation fidelity

Rebuilt the Appendix A equation list from the twelve canonical metric JSON records. Equations are displayed as block math outside the Markdown table. In particular:

- ERQ preserves the `rank_q` subscript in both Hit@k and reciprocal-rank expressions, including the complete MRR summation over `Q`.
- NMC is copied exactly from its canonical `equation.latex` field.
- LCD's `|E_C|` and ERQ's `|Q|` remain outside the table and cannot split Markdown columns.

Added `scripts/check_preprint_appendix_equations.py`, which compares all twelve appendix entries exactly against the canonical `equation.latex` values. The check is included in the repository CI.

## 4. Interpretation boundary

The updated package remains a synthetic protocol demonstration. The work does not claim empirical validity for the twelve metrics, probability calibration, inter-analyst reliability, predictive validity, causal effect, or CMPA superiority over expert inspection. Revision 8 is proposed for independent approval as a methodological preprint.