# DIO-MF 0.1.1 — publication preparation

## Status

Release candidate only. This package prepares the successor manuscript and its deposit metadata. It is not a Zenodo or Figshare deposit and is not authorized for publication. The published 0.1.0 record and its PDF remain untouched.

## Changes relative to 0.1.0

- Adds the author identity block: Daniel Beránek; Independent Researcher, Brno, Czech Republic; dan@danielberanek.cz; ORCID 0009-0004-0050-0264.
- Adds the final English chapter **Methodological Note on AI Use** and its Czech counterpart.
- Restores the full 19-term approved keyword profile `dio-mf-preprint` from registry version 2.13.3; the same ordered list is intended for paper keywords and repository metadata.
- Adds a separate, shorter Zenodo AI disclosure in `metadata.notes`, outside the main Description.
- Prepares a shorter secondary-platform note template that points to the canonical Zenodo record once its DOI exists.
- Keeps the existing methodology, metric specifications, equations, and synthetic CMPA demonstration unchanged.

## Canonical keyword profile

Source: [`metadata/keywords.json`](https://github.com/dan-beranek/dio-odi-reference-model/blob/main/metadata/keywords.json), profile `dio-mf-preprint`, registry version `2.13.3`.

The complete resolved sequence contains 19 terms. It must not be reduced to the previous ten-term hard-coded list.

```text
Digital Identity Optimization; DIO; Ontology of Digital Identity; ODI; digital identity; identity reconstruction; knowledge graphs; DIO Measurement Methodology; multi-metric methodology; metric configurations; Cross-Metric Pattern Analysis; measurement validity; observation domain; semantic coherence; entity resolution; Merge Failure; Semantic Fragmentation; Temporal Discontinuity; provenance
```

The Czech manuscript carries a parallel Czech-language projection in the same concept order:

```text
Digital Identity Optimization; DIO; Ontology of Digital Identity; ODI; digitální identita; rekonstrukce identity; znalostní grafy; DIO Measurement Methodology; vícemetriková metodologie; konfigurace metrik; Cross-Metric Pattern Analysis; validita měření; doména pozorování; sémantická soudržnost; rozpoznávání entit; Merge Failure; Semantic Fragmentation; Temporal Discontinuity; provenience
```

## AI disclosure placement

1. **PDF / full-text manuscript:** the full methodological note is the final chapter, after References, Appendix A, and the Version and reproducibility note.
2. **Zenodo:** the shorter text is prepared as the separate Additional Notes field (`metadata.notes` in the legacy deposit API), not appended to the main Description/abstract. The platform UI also supports additional descriptions with a Notes type and language.
3. **Figshare / SSRN / ResearchGate:** use the shorter secondary-platform statement. Once the Zenodo DOI is assigned, replace `{zenodo_doi_url}` with the canonical DOI URL. Do not invent a DOI in advance.

## Affiliation mapping

The affiliation is stored in the candidate manifest as `author.affiliation` and must be exported to Zenodo `creators[0].affiliation`. It must also appear in the visible manuscript header. For Figshare, map the same value to the contributor's institution/affiliation field. The account-level Zenodo profile should also show the same affiliation; a record-level field does not change profile settings.

## Website decision — deliberately pending

The candidate is not added to `data/publications.json` and is not deployed to the public site by this preparation. The 0.1.0 page therefore remains untouched. At release, the recommended scholarly versioning is to retain 0.1.0 as a historical version and publish 0.1.1 as the latest version under its own versioned URL, with an explicit supersedes/previous-version relation. Replacing the 0.1.0 page in place would weaken the historical link between the existing DOI and the exact web text it identifies. This recommendation is not implemented here.

## Publication gates

- Validate all 19 keywords against the live canonical registry before any deposit.
- Confirm creator affiliation and ORCID in the Zenodo draft preview.
- Confirm the separate AI note appears outside Description.
- Verify PDF text, PDF document metadata, and the final-page AI chapter.
- Complete and validate the unified Zenodo + Figshare publisher.
- Require explicit author approval for each deposit publication action.
- Do not create a DOI, deposit, publish, or deploy this candidate as part of this preparation.
