# Response to red-team review — Revision 8

**Disposition:** the assignment-time issue is corrected in CMPA demonstration 1.0.3. The equation source is exact in Revision 8; the verification has been extended to the actual generated web and PDF input paths.

## 1. Assignment time scope for B

CMPA demonstration 1.0.2 is retained unchanged as a historical, commit-pinned package. The correction is released as version 1.0.3.

Removed assignment-level `valid_from` and `valid_to` from `ASG-B-CURRENT` in the positive, negative, and missing-mapping fixtures.

- In the positive and missing-mapping fixtures, the independent synthetic anchor supports that B is distinct from A.
- The anchor does not establish that the specific representation-to-referent assignment began on 2022-01-01.
- In the negative fixture, the assignment remains disputed and has no independent mapping evidence.
- The two B affiliation assertions retain their own `valid_from: 2022-01-01` and open-ended `valid_to`; these dates qualify the affiliation claim, not the identity assignment.

The 1.0.3 reproducer now checks these conditions across all three scenarios. The package manifest and deterministic ZIP are generated from the same seven payload files.

## 2. Appendix A equation source and generated exports

A direct machine comparison of the Revision 8 Markdown at commit `d79162a` confirmed that its NMC and ERQ equation lines already matched their canonical `equation.latex` values verbatim. The alleged symbol loss was not present in that source file, so the TeX strings have not been altered merely to create a diff.

The check has instead been extended across the actual export paths:

- all twelve Appendix A entries are compared with the canonical JSON records;
- generated `build/paper.md` must retain each non-null equation inside a `$$...$$` display block;
- generated publication HTML must retain each expression inside MathJax display delimiters and load MathJax 3;
- Pandoc converts all ten non-null canonical equations to MathML, and the output must retain each original TeX string;
- the PDF workflow uses Pandoc's `tex_math_dollars` reader extension and XeLaTeX, and now runs on pull requests with checks that a non-empty PDF is produced and contains the NMC and MRR sections.

## 3. Interpretation boundary

The demonstration remains synthetic. It does not empirically validate the twelve metrics, establish probability calibration, inter-analyst reliability, predictive validity or causal effect, or demonstrate CMPA superiority over expert inspection. These corrections address protocol consistency and export fidelity only.
