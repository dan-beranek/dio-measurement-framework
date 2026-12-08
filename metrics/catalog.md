# Initial Metric Catalogue

**Version:** 0.1.0  
**Status:** Provisional candidate catalogue

This catalogue consolidates the initial DIO-MF metric candidates. The descriptions are starting specifications for research and operational refinement. They do not claim empirical validation, standardization, or demonstrated predictive validity.

## Status vocabulary

- **Candidate:** a metric concept and initial calculation direction have been identified; operational details still require specification.
- **Operationalization required:** the concept is identifiable, but the calculation, input contract, or interpretation needs further definition.
- **Experimental:** a theoretical or model-internal signal that requires a dedicated experimental setup before it can be treated as an operational metric.

## 1. SCI — Semantic Coherence Index

**Area:** Semantic alignment  
**Status:** Candidate

Estimates the semantic alignment among multiple representations of the same identity using their embedding vectors.

An initial formulation is the mean pairwise cosine similarity:

SCI = 2 / (n(n − 1)) × Σ(i < j) cosim(zᵢ, zⱼ)

where zᵢ and zⱼ are representation embeddings and n is the number of representations.

**Preserve:** the full pairwise cosine-similarity matrix, source and representation identity, embedding model/version, language, preprocessing, and the set of included pairs. The mean is only an aggregate view.

**Open specification questions:** representation selection, language and model comparability, handling of missing representations, and the effect of source duplication.

## 2. DE — Disambiguation Entropy

**Area:** Disambiguation  
**Status:** Candidate

Describes uncertainty in a candidate-entity distribution produced by a disambiguation process.

H(X) = −Σᵢ p(xᵢ) log₂ p(xᵢ)

A normalized form may be used where the candidate set contains more than one candidate:

DE_norm = H(X) / log₂(k)

where k is the number of candidates with defined probabilities.

**Preserve:** the candidate set, probability distribution, candidate-generation procedure, ranking context, and both raw and normalized entropy where applicable.

Entropy describes the distribution, not whether the selected entity is correct. Ground-truth evaluation belongs to retrieval or disambiguation evaluation.

## 3. GAS — Graph Authority Score

**Area:** Graph position and influence  
**Status:** Operationalization required

A candidate measure of an entity's structural position in a graph, informed by the importance and relevance of connected nodes and relations.

Eigenvector centrality and graph neural network (GNN) message passing are candidate computational approaches. They are not yet a single fixed formula for GAS.

**Preserve:** graph scope, node and edge definitions, edge weights, direction, relation types, source quality/provenance, algorithm, parameters, and node-level scores.

**Open specification questions:** whether GAS should be a single operational metric or a family of graph-position measures, and how source relevance and edge semantics should affect weighting.

## 4. IC — Invariance Coefficient

**Area:** Semantic invariance  
**Status:** Operationalization required

Examines the stability of identity interpretation across semantically equivalent prompt or query variants.

A practical operationalization could compare canonical facts or extracted identity elements across controlled variants, aggregate output distances, and optionally transform the distance into a bounded stability value. One candidate transformation is:

IC = 1 / (1 + D_out)

The distance definition, extraction protocol, equivalence criteria, and scale must be specified before results can be compared.

**Preserve:** prompt/query variants, equivalence rationale, model and version, extracted outputs, canonicalization procedure, pairwise distances, and the aggregation rule.

Lipschitz continuity is a theoretical lens for sensitivity, not a substitute for an operational measurement protocol.

## 5. LCD — Local Cluster Density

**Area:** Local structure  
**Status:** Operationalization required

The initial idea combines geometric compactness of embeddings and topological density of a local graph. These are distinct properties and should be reported separately rather than silently blended into one value.

A graph-density formulation for an undirected simple graph is:

ρ = 2|E| / (n(n − 1))

Geometric compactness may be described through within-cluster distances or another explicitly specified embedding-space statistic.

**Preserve:** cluster membership, point embeddings or distance matrix, graph nodes and edges, neighborhood definition, and the separate geometric and topological outputs.

## 6. PPR — Personalized PageRank Reachability

**Area:** Graph reachability  
**Status:** Candidate

Describes the reachability of an identity node from an explicitly defined set of trusted or relevant seed nodes using Personalized PageRank.

**Preserve:** graph snapshot, seed set and rationale, restart parameter, edge direction and weighting, convergence settings, and node-level scores.

The seed set is part of the measurement context: changing it can change the result.

## 7. NMC — Neighborhood Message Coherence

**Area:** Relational semantics  
**Status:** Candidate

Estimates semantic compatibility between a canonical identity representation and an aggregate representation of its graph neighborhood.

An initial calculation direction is cosine similarity between the canonical identity embedding and an aggregated neighborhood embedding.

**Preserve:** neighborhood definition, included nodes and relation types, aggregation method, embeddings, weights, and the resulting similarity values.

## 8. ERQ — Entity Retrieval Quality

**Area:** Retrieval and resolution  
**Status:** Candidate

Evaluates whether a retrieval process returns the correct entity within a ranked result list, using a defined ground-truth set.

Candidate measures include:

- **Hit@k:** whether the correct entity occurs within the first k results;
- **MRR:** the reciprocal rank of the first correct result, averaged across queries.

**Preserve:** queries, candidate result lists and ranks, relevance judgments, ground-truth version, retrieval system/version, and evaluation scope.

ERQ requires explicit relevance judgments. It should not be inferred from retrieval confidence alone.

## 9. CLC — Cross-Layer Consistency

**Area:** Cross-layer relations  
**Status:** Operationalization required

Examines consistency of identity assertions across structural, narrative, and relational layers.

A candidate approach is to identify assertion correspondences across layer pairs and classify or weight their consistency. The assertion-matching and conflict taxonomy must be specified before aggregation.

**Preserve:** source assertions, layer assignments, pairwise correspondences, conflict types, weights, and unresolved cases.

A high aggregate consistency value must not conceal a small number of consequential contradictions.

## 10. ABI — Attention Binding Indicator

**Area:** Experimental model-internal signals  
**Status:** Experimental

A theoretical candidate concerning attention-weight patterns associated with identity elements or identity-bearing context within a model.

This candidate requires a controlled experimental setup, model-specific access, a defined extraction procedure, and evidence that the measured attention signal is interpretable for the intended question.

It should not be treated as a general measure of identity importance or model understanding without such evidence.

## 11. NME — Neighborhood Message Entropy

**Area:** Relational diversity  
**Status:** Candidate

Describes the entropy of semantic or relation categories represented in an identity's neighborhood.

A Shannon-entropy formulation may be used over a declared category distribution:

NME = −Σᵢ p(cᵢ) log₂ p(cᵢ)

**Preserve:** category taxonomy, category assignment procedure, neighborhood boundary, probability/frequency distribution, and graph snapshot.

The category system and sampling boundary are essential parts of the result.

## 12. LCov — Layer Coverage

**Area:** Identity-element coverage  
**Status:** Operationalization required

Describes the coverage of a declared set of identity elements across the structural, narrative, and relational layers.

A weighted coverage formulation may be considered:

LCov = Σᵢ wᵢ Iᵢ / Σᵢ wᵢ

where Iᵢ indicates whether a declared element is observed and wᵢ is its documented weight.

The reference set must be scoped to a research question, entity type, or declared comparison design. It must not be presented as a universal checklist of what every identity should contain.

**Preserve:** reference-set definition and version, weights, element evidence, layer assignments, and missing/unknown distinctions.

## Interpretation across the catalogue

The metrics describe different properties and may have different scales, inputs, and maturity levels. Their values must not be added, averaged, or otherwise combined into a universal identity score by default.

Cosine similarity, Shannon entropy, eigenvector centrality, PageRank, graph message passing, and other calculation techniques belong to the separate [Mathematical and Computational Methods Catalogue](../methods/catalog.md). A method can support more than one metric.
