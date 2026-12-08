# DIO Measurement Framework — Architecture

**Version:** 0.1.0  
**Status:** Research and specification draft

## 1. Purpose and research orientation

The DIO Measurement Framework (DIO-MF) defines a multi-metric architecture for observing, describing, comparing, and researching configurations of digital identity representations.

It is designed to make the internal structure of measurement results available for analysis. A metric value is an aggregate description; the distribution of observations, the elements contributing to it, their relations, and their provenance remain part of the measurement object.

DIO-MF supports two related orientations:

- **Research:** identify and understand load-bearing elements, relationships, configurations, and recurring patterns through empirical observation.
- **Optimization:** identify missing or underrepresented elements and investigate potential additions or interventions through explicit, evidence-based hypotheses.

The framework does not prescribe a universal ideal identity configuration. Configurations are discovered and investigated empirically.

## 2. Foundational principles

> Metrická hodnota je agregovaný popis. Metrická konfigurace je předmět pozorování. Vzájemné konfigurace napříč metrikami jsou předmětem výzkumu.

The architecture follows six commitments:

1. **Multi-metric measurement.** Different metrics observe different properties and dimensions. No single metric is expected to describe the whole identity representation.
2. **No composite score.** Metric results are not collapsed into one universal score, rank, or maturity index.
3. **Configuration-oriented observation.** The elements and relations underlying an aggregate value remain inspectable.
4. **Cross-metric analysis.** Relationships between metric outputs are examined in a distinct analytical layer, not encoded as another metric.
5. **Empirical pattern discovery.** Recurring configurations and deviations are identified from observed data rather than predefined as ideal.
6. **Traceability and reproducibility.** Each result retains its source context, observation time, method, parameters, and version information.

## 3. Object of measurement

The primary object is a bounded set of digital identity representations associated with an entity and observed in a defined context.

The framework distinguishes:

- **Entity:** the referent whose identity is being studied.
- **Representation:** a source-dependent expression or portrayal of that entity.
- **Identity element:** an identifiable claim, attribute, name, description, role, identifier, or other unit extracted from a representation.
- **Relation:** a typed connection between entities, representations, or identity elements.
- **Source:** the document, page, dataset, system, or other origin from which evidence is obtained.
- **Observation:** a time- and context-bounded measurement event that applies one or more methods to a defined set of inputs.

These objects are related but not interchangeable. In particular, one entity may have multiple representations, and a representation may contain multiple identity elements and relations.

## 4. Identity representation layers

The initial framework organizes observations across three analytical layers. They are complementary views, not mutually exclusive compartments.

### 4.1 Structural layer

The identifiable and relatively explicit components of a representation: names, identifiers, attributes, entities, classifications, factual claims, and other discrete elements.

### 4.2 Narrative layer

The descriptive and interpretive content through which an identity is presented: summaries, biographies, descriptions, topical associations, claims, and recurring semantic themes.

### 4.3 Relational layer

The connections between an entity and other entities, sources, concepts, representations, and identity elements, including the structure and contextual significance of those connections.

A single identity element may be relevant to more than one layer. Layer assignment must therefore be represented as an analytical annotation rather than an assumption that every element belongs to exactly one layer.

## 5. Metric architecture

Metrics are organized into complementary areas. The initial catalogue contains candidates concerning:

- semantic alignment and invariance;
- disambiguation and retrieval;
- graph position and neighborhood relations;
- local structure and density;
- cross-layer consistency;
- identity-element coverage;
- experimental model-internal signals.

The catalogue is provisional. Inclusion means that a metric is a candidate for specification and study, not that it has been validated.

A metric is distinct from the mathematical or computational method used to calculate it. For example, cosine similarity is a method that may support Semantic Coherence Index or Neighborhood Message Coherence; it is not itself an additional DIO-MF metric.

## 6. Metric observation and output

A metric observation should retain more than its aggregate value. Depending on the metric, the result may include:

- aggregate value and scale;
- element-level values or labels;
- distributions and frequency information;
- pairwise comparison matrices;
- graph nodes, edges, weights, and relevant subgraphs;
- clusters, group memberships, and outliers;
- configuration descriptors;
- input and source references;
- method, model, parameter, and metric-specification versions;
- uncertainty, missingness, and interpretation notes.

The result schema is metric-dependent. Not every metric produces every output type. The framework requires preservation of the outputs necessary to reconstruct and interpret the aggregate.

## 7. Cross-Metric Pattern Analysis

Cross-Metric Pattern Analysis (CMPA) examines the relations and configurations that appear across multiple metric outputs.

Its objects of study include recurring combinations, co-occurring elements, correlations, clusters, deviations, bridging elements, and changes over time. CMPA is an analytical layer rather than a metric: it does not contribute another scalar to a score.

The analytical layer is specified separately in [Cross-Metric Pattern Analysis](cross-metric-pattern-analysis.md).

## 8. Research and optimization

The research orientation asks what configurations occur, how they are structured, which elements or relations appear load-bearing, and whether comparable patterns recur across entities or contexts.

The optimization orientation uses those findings to formulate hypotheses about missing, weakly represented, or potentially useful identity elements and relations. An intervention is a hypothesis to be tested against subsequent observations, not an automatic consequence of a metric value.

Both orientations use the same underlying observation model. Optimization must not discard the empirical record that motivated a proposed change.

## 9. Comparative and longitudinal analysis

Comparative analysis examines multiple entities or representations under sufficiently explicit and compatible observation conditions. Differences in source coverage, sampling, language, method version, or time must remain visible.

Longitudinal analysis compares observations across defined time points. It should distinguish actual changes in representations from changes caused by data collection, model updates, metric specifications, or other methodological differences.

Where measurement methods change, results should retain method-version identifiers and should not be treated as directly comparable without an explicit compatibility assessment.

## 10. Data, provenance, and reproducibility

Each observation should retain:

- the entity and representations in scope;
- source identifiers and retrieval context;
- observation timestamp and relevant temporal scope;
- extraction and normalization procedures;
- metric and method versions;
- model identifiers and parameters, where applicable;
- transformations and exclusions;
- access, licensing, and reuse constraints;
- links to the outputs needed for inspection or reproduction.

Sensitive or irrelevant personal data should not be collected merely because it is available. The framework measures representations and their observable configurations; it does not authorize intrusive profiling.

## 11. Framework outputs

DIO-MF may produce:

- metric-level results with underlying distributions and observations;
- representation and identity-element inventories;
- relation and graph descriptions;
- cross-metric configurations and analytical findings;
- comparative and longitudinal profiles;
- documented research findings;
- optimization hypotheses and subsequent evaluation records.

A multidimensional profile is descriptive. It is not a rank or a hidden composite score.

## 12. Framework development

Version 0.1.0 establishes the architecture and initial candidate catalogue. Further work should specify the data model, metric contracts, operational procedures, validation datasets, and reproducibility requirements.

Development should proceed through explicit revisions. Proposed metrics and methods should carry maturity labels and should not be presented as validated before supporting empirical work exists.
