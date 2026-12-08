# Cross-Metric Pattern Analysis

**Abbreviation:** CMPA  
**Version:** 0.1.0  
**Status:** Analytical-layer draft

## 1. Purpose

Cross-Metric Pattern Analysis (CMPA) investigates configurations and relationships that emerge across the outputs of multiple DIO-MF metrics.

Its central question is not only what value a metric produced, but which elements, relations, distributions, and structures contributed to that result—and whether comparable configurations appear in other metrics, representations, entities, or observations.

CMPA is an analytical layer, not an additional metric and not a composite identity score.

## 2. Analytical inputs

CMPA may use:

- aggregate metric values;
- element-level observations;
- distributions and frequency profiles;
- pairwise similarity or distance matrices;
- graph structures and edge weights;
- cluster memberships;
- layer annotations;
- source and provenance metadata;
- time-indexed observations.

The analytical input should retain links to the underlying Metric Results. A cross-metric finding should be traceable to the observations from which it was derived.

## 3. Pattern families

The initial research scope includes:

### Recurring combinations

Combinations of identity elements or metric characteristics that repeatedly appear together, within one identity or across multiple identities.

### Co-occurrence structures

Elements, attributes, or relations whose joint appearance is more informative than their isolated frequency.

### Cross-metric associations

Relationships between outputs of different metrics, including statistical associations and structural correspondences. Association alone does not establish a causal relationship.

### Clusters and profiles

Groups of observations with similar multidimensional configurations. A profile is a descriptive vector of metric results, not a rank or classification by default.

### Deviations and anomalies

Observations that differ from recurring configurations or from a declared comparison group. A deviation is a research lead, not automatically a defect.

### Bridging elements

Elements or relations that connect otherwise separate clusters, representation layers, source groups, or semantic neighborhoods.

### Temporal configurations

Patterns that persist, emerge, weaken, or disappear across successive observations. Analysis should distinguish identity change from changes in sources or measurement procedures.

## 4. Multidimensional profiles

A descriptive profile may be represented as:

D(e) = [SCI, DE, GAS, IC, CLC, ERQ, ...]

The vector preserves the values of several complementary metrics for entity or representation e. It is not a composite score. The metrics may have different scales, distributions, coverage, and uncertainty.

Before comparing profiles, an analysis should document:
- metric versions and compatible scales;
- missing or unavailable measurements;
- source and representation coverage;
- normalization or transformation procedures;
- observation windows and other contextual differences.

Standardization may be useful for a particular analytical procedure, but transformed values should be kept separate from original metric outputs.

## 5. Analytical procedures

Depending on the research question and available data, CMPA may use:

- correlation and association analysis;
- co-occurrence and contingency analysis;
- clustering of multidimensional observations;
- network and graph analysis;
- similarity and distance analysis;
- distribution comparison;
- anomaly detection;
- longitudinal sequence and change analysis.

No procedure is mandatory for every dataset. The selected method, parameters, input version, and limitations should be recorded.

## 6. Research workflow

1. **Declare the scope.** Identify entities, representations, sources, observation window, and eligible metric results.
2. **Inspect metric outputs.** Review aggregate values together with element-level results, distributions, and relations.
3. **Prepare compatible inputs.** Document missingness, scale handling, metric versions, and transformations.
4. **Explore configurations.** Examine combinations, associations, clusters, deviations, and bridging elements.
5. **Trace findings.** Link each pattern to the source observations and metric results that support it.
6. **Formulate hypotheses.** Explain what may account for the observed configuration and what further observation could test that explanation.
7. **Compare or repeat.** Examine the pattern across other identities, contexts, or time points.

## 7. Interpretation

CMPA findings are descriptive and investigative. Correlation is not causation; cluster membership is not a quality judgment; rarity is not necessarily a weakness; and deviation is not automatically an error.

A pattern can become a candidate for further study when it recurs, has a clear empirical basis, and remains interpretable under changes in context or observation procedure.

## 8. Research and optimization connection

In the research branch, CMPA helps identify load-bearing elements, recurring structures, and relationships that may explain how an identity representation is assembled or interpreted.

In the optimization branch, the same analysis can reveal absent or underrepresented elements, potential bridging relationships, and opportunities for a controlled intervention. Such findings should produce explicit hypotheses and be evaluated through later observations, rather than being converted directly into automatic changes.
