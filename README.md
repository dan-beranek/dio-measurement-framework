# DIO Measurement Framework (DIO-MF)

**Version:** 0.1.0  
**Status:** Initial research and specification draft  
**Author:** Daniel Beránek  
**ORCID:** [0009-0004-0050-0264](https://orcid.org/0009-0004-0050-0264)

The **DIO Measurement Framework (DIO-MF)** is a multi-metric measurement and analytical framework for observing, describing, comparing, and researching digital identity configurations.

DIO-MF belongs to the broader **Digital Identity Optimization (DIO)** and **Ontology of Digital Identity (ODI)** research corpus. It is maintained as a standalone, versioned research artifact so that its measurement architecture, metric specifications, and methodological development can be cited independently.

## Foundational principle

> Metrická hodnota je agregovaný popis. Metrická konfigurace je předmět pozorování. Vzájemné konfigurace napříč metrikami jsou předmětem výzkumu.

A metric value is a useful aggregate description, but it does not exhaust the measurement result. DIO-MF therefore preserves element-level observations, distributions, relationships, provenance, and the configurations from which aggregate values are derived. It does not reduce a digital identity to one composite score.

## What the framework does

DIO-MF organizes measurement into complementary metric areas and provides an analytical layer for examining configurations within and across metrics. Its intended research uses include:

- describing the structural, narrative, and relational layers of digital identity representations;
- observing the distribution and relationships of identity elements;
- detecting recurring cross-metric configurations, deviations, clusters, and bridging elements;
- comparing identity representations and examining their development over time;
- supporting evidence-based research and the formulation of optimization hypotheses.

The framework has two related orientations:

1. **Research:** identify and understand load-bearing elements, relationships, configurations, and recurring patterns from empirical observations.
2. **Optimization:** identify missing, underrepresented, or potentially useful elements and formulate testable hypotheses about interventions that may strengthen desired configurations.

Neither branch assumes in advance that a single configuration is universally correct or ideal.

## Core design commitments

- **Multi-metric:** use complementary metrics to observe different properties of identity representations.
- **Non-composite:** do not collapse the metric battery into one overall score or rank.
- **Configuration-oriented:** retain the internal composition and distribution behind each metric value.
- **Cross-metric:** study relations and recurring patterns across metric outputs as a distinct analytical layer, not as another metric.
- **Empirical:** discover and investigate configurations from observations rather than prescribing them in advance.
- **Traceable:** preserve sources, context, method versions, provenance, and observation time.

## Repository structure

- [docs/architecture.md](docs/architecture.md) — framework architecture and research orientation.
- [docs/observation-model.md](docs/observation-model.md) — measurement objects, observations, and provenance.
- [docs/cross-metric-pattern-analysis.md](docs/cross-metric-pattern-analysis.md) — cross-metric analytical layer.
- [metrics/catalog.md](metrics/catalog.md) — initial metric catalogue and maturity labels.
- [metrics/metric-specification-template.md](metrics/metric-specification-template.md) — template for operational metric specifications.
- [methods/catalog.md](methods/catalog.md) — mathematical and computational methods, distinct from metrics.
- [CHANGELOG.md](CHANGELOG.md) — version history.
- [CITATION.cff](CITATION.cff) — citation metadata.
- [.zenodo.json](.zenodo.json) — metadata for independent archival.

## Maturity and interpretation

Version 0.1.0 establishes the initial architecture and an explicitly provisional metric catalogue. Inclusion in the catalogue does **not** mean that a metric has been empirically validated, standardized, or shown to predict a particular outcome. Metric definitions, operational procedures, datasets, and validation evidence will be refined independently.

Metric values must be interpreted with their underlying observations, distributions, context, and provenance. The framework is intended for research and analysis, not for unqualified ranking or automated judgments about the worth, legitimacy, or trustworthiness of a person or organization.

## Relationship to DIO/ODI

DIO-MF is a standalone framework within the DIO/ODI research corpus. It builds on the conceptual and semantic foundations of DIO/ODI while defining its own measurement architecture and release lifecycle. It is not the Reference Vocabulary, the Reference Model, or an application mapping.

- DIO/ODI hub: https://danielberanek.cz/manifest-dio/
- DIO/ODI Reference Model: https://github.com/dan-beranek/dio-odi-reference-model
- Reference Model DOI: https://doi.org/10.5281/zenodo.24085589
- Author: https://orcid.org/0009-0004-0050-0264

## Releasing and obtaining a DOI

Before the first release, enable this repository in the Zenodo GitHub integration. In Zenodo, open the profile menu, choose **GitHub**, select **Sync now**, and enable this repository. Zenodo archives releases created after the repository has been enabled.

Then open the repository's [Publish versioned release workflow](https://github.com/dan-beranek/dio-measurement-framework/actions/workflows/publish-release.yml), select **Run workflow**, keep the tag as **v0.1.0** and the target as **main**, and start the workflow. It creates the GitHub release and tag using the versioned release notes in RELEASE_NOTES/.

After Zenodo has processed the release, add the assigned version DOI and the concept DOI to this README and the citation metadata. The version DOI identifies this release; the concept DOI identifies the evolving DIO-MF record.

## License

Unless stated otherwise, the documentation and framework specification in this repository are licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. See [LICENSE](LICENSE).

## Citing this version

A version-specific DOI will be assigned when release **v0.1.0** is archived through Zenodo. The repository-level citation metadata is maintained in [CITATION.cff](CITATION.cff).
