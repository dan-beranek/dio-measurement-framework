# From Metric Values to Configurations: A Multi-Metric Methodology for Observing Digital Identity Representations within Digital Identity Optimization (DIO)
## DIO Measurement Methodology (DIO-MF)


**Daniel Beránek**  
Independent Researcher, Brno, Czech Republic  
[dan@danielberanek.cz](mailto:dan@danielberanek.cz)  
**ORCID:** [0009-0004-0050-0264](https://orcid.org/0009-0004-0050-0264)  
**Publication:** DIO-MF version 0.1.1; complete full-text manuscript (editorial revision 1)  
**Project:** https://method.danielberanek.cz/  
**Reference Model:** https://doi.org/10.5281/zenodo.24085589

---

## Abstract

Digital entities are represented across multiple platforms, datasets, knowledge graphs, documents, and information systems. These representations may overlap, diverge, omit relevant elements, or connect to different surrounding entities. Aggregate metrics can summarize selected properties, while disaggregated reports can expose component values and provenance. The remaining methodological problem is how to connect those observations reproducibly when they concern uncertain referent assignments, shared source lineages, and claims with different periods of validity. This paper presents the DIO Measurement Methodology (DIO-MF), a developing multi-metric methodology for observing, describing, comparing, and researching metric configurations derived from observations of digital identity representations. It distinguishes metric values, metric configurations, execution configurations, and hypotheses that associate representations with referents. It organizes observations across structural, narrative, and relational layers and specifies a provisional Cross-Metric Pattern Analysis (CMPA) protocol based on explicit representation, assertion, query, time, assignment, and source-lineage identifiers. A positive and negative synthetic case involving two namesakes, a legitimate affiliation change, and duplicated copies of one profile demonstrate evidence-sensitive diagnostic joins: a merge is supported when distinct referents are independently established and remains unresolved when that evidence is removed. The example is deterministic but is not an empirical validation study. The initial catalogue contains twelve metric specifications at different maturity levels; none is classified as operational or validated for a declared scope. The paper defines the scope and architecture of the methodology, makes its interpretation boundaries explicit, and outlines a metric-specific validation agenda.

**Keywords:** Digital Identity Optimization; DIO; Ontology of Digital Identity; ODI; digital identity; identity reconstruction; knowledge graphs; DIO Measurement Methodology; multi-metric methodology; metric configurations; Cross-Metric Pattern Analysis; measurement validity; observation domain; semantic coherence; entity resolution; Merge Failure; Semantic Fragmentation; Temporal Discontinuity; provenance

## 1. Introduction

A digital entity rarely appears in only one place or in one representational form. A person, organization, product, research project, or other entity may be described through web pages, structured records, social profiles, identifiers, knowledge graphs, publications, directories, and machine-generated summaries. Each source exposes a partial representation. The representations may agree, complement one another, contradict one another, or remain disconnected.

The resulting analytical problem is not simply whether a particular page is well written or whether an entity appears in a search result. It is how a bounded set of representations relates to one another and to the sources, elements, and connections from which they are constructed. Entity resolution addresses the identification and matching of records that refer to the same real-world entity (Köpcke et al., 2010), but a broader analysis may also need to examine the semantic alignment, graph position, coverage, retrieval behaviour, and cross-layer relations of the representations being resolved. These are related but non-equivalent questions.

A score-centred approach can obscure this complexity. An aggregate value may be useful for summarization or comparison, yet it can conceal the pairwise observations, candidate distributions, graph structures, conflicts, exclusions, and source conditions that produced it. Two entities may receive the same aggregate value for materially different reasons. Conversely, a change in a value may reflect a changed representation, a different source sample, an updated embedding model, or a modified calculation procedure. Without the metric configuration and provenance behind the value, those explanations are difficult to distinguish.

DIO-MF addresses this limitation through a deliberately multi-metric approach. It does not attempt to combine all observations into a universal identity score. Instead, it retains metric configurations behind metric outputs and makes relationships among those configurations available for separate analysis.

The methodological principle is:

> **A metric value is an aggregate description. A metric configuration is the object of observation. Relationships between configurations across metrics are the subject of research.**

In this paper, *metric configuration* means the observed structure behind a metric result: the relevant elements, distributions, relations, intermediate outputs, exclusions, and provenance. It must not be confused with an *execution configuration*, which means the model, software, parameters, preprocessing, and other settings used to produce an observation. Both matter, but they answer different questions.

### 1.1 Contributions

This paper makes five methodological contributions:

1. It defines a bounded, entity-centred object of observation based on digital representations and their identity-bearing elements, rather than treating an individual page or aggregate score as the complete object.
2. It organizes observations across structural, narrative, and relational layers while allowing metrics to span more than one layer.
3. It distinguishes metric values from the configurations that generate them, and separates metric constructs from the computational methods used to operationalize them.
4. It introduces Cross-Metric Pattern Analysis (CMPA) as a distinct analytical layer for examining recurring or interacting configurations without collapsing them into a composite score.
5. It establishes traceability, explicit maturity states, interpretation boundaries, and a validation agenda as integral parts of the methodology.

DIO-MF is presented as a methodological proposal and a developing research artefact. The contribution is the architecture and specification discipline described here, not a claim that the initial catalogue has already demonstrated predictive validity or practical effectiveness.

## 2. Scope and object of measurement

### 2.1 Digital identity as a bounded set of representations

For the purposes of DIO-MF, *digital identity* refers to the set of digital representations, identity-bearing elements, assertions, and relations associated with a declared entity within a bounded observation context. The term does not imply that the methodology measures personhood, an entity's intrinsic identity, or the full meaning of identity in legal, psychological, or social contexts. The object of observation is the bounded set of digital representations and their identity-bearing elements, assertions, and relations.

A study must declare the entity being examined, the intended inference, the representation set, the sources, and the observation period. The representation set is not assumed to be complete. It is a sample or bounded collection selected according to explicit inclusion and exclusion rules. The choice of sources therefore forms part of the measurement context rather than a neutral technical detail.

An observation may include multiple representations of one entity, multiple identity-bearing elements within each representation, and relations among representations, sources, concepts, and other entities. It may also include uncertainty: a source may be unavailable, an assertion may be ambiguous, or a relation may be inferred rather than explicitly stated. Such states should remain distinguishable in the retained data.

### 2.2 Three representation layers

DIO-MF uses three complementary layers to organize identity-bearing observations:

| Layer | Scope | Illustrative elements |
|---|---|---|
| **Structural** | Explicit components of a representation | Names, identifiers, attributes, classifications, factual claims |
| **Narrative** | Descriptive and semantic content | Biographies, summaries, descriptions, topical associations, recurring semantic themes |
| **Relational** | Connections among represented entities and information objects | Links among entities, sources, concepts, representations, and identity elements |

The layers are analytical perspectives, not mutually exclusive compartments. A name can be a structural element while also appearing in a narrative context. A publication may be a source, a relational node, and evidence for a structural claim. Metrics may observe one layer or relations spanning several layers.

The layered organization is intended to make the scope of an observation explicit. It does not assume that every entity type requires the same elements or that every layer must be equally populated. A layer-specific observation is meaningful only in relation to a declared research question and source scope.

### 2.3 Observation boundary

A defensible observation requires at least:

- a declared entity and entity type;
- an explicit representation set and source-selection procedure;
- an observation time or time window;
- language, geographic, platform, or domain scope where relevant;
- extraction, normalization, deduplication, and exclusion procedures;
- metric and method versions, model identifiers, and parameters;
- retained source references and provenance;
- distinctions among observed absence, unknown state, unavailable evidence, and non-applicability.

The boundary determines what a result can describe. A measurement based on a narrow source set cannot be generalized to all digital representations of an entity. Likewise, a missing statement in the observed corpus is not proof that the statement does not exist elsewhere.

### 2.4 Referents, representations, and assignment hypotheses

DIO-MF must not assume that entity resolution has already been solved. It distinguishes four objects:

- **Referent:** the real-world entity a study intends to discuss. A referent may be represented in a study by a local reference record or, where independently available, a stable identifier.
- **Representation:** a source-bounded digital record, page, profile, document, or other information object that contains identity-bearing material.
- **Assignment hypothesis:** a proposition that a particular representation refers to a particular referent. It records a proposed or adjudicated mapping; it is not identical to the referent and is not the same thing as the output of a resolver. The mapping may be time-bounded, but that temporal scope must be established independently of the claims contained in the representation.
- **Observer output:** a system-produced candidate, match, cluster, rank, confidence value, or decision. It is evidence about the behaviour of that system, not ground truth by definition.

An assignment record should preserve at least `representation_id`, `referent_hypothesis_id`, `assignment_state`, `evidence_refs`, `recorded_at`, and `adjudication_basis`. Assignment-level `valid_from` and `valid_to` are optional: they should be populated only when independent evidence supports a time-bounded representation-to-referent mapping. They must not be copied from the validity interval of an assertion contained in the representation. A confirmed assignment requires evidence independent of the system output being evaluated. If the same matcher creates both the candidate grouping and the reference labels used to score that grouping, the evaluation is circular.

Three time dimensions must remain distinct. **Assertion valid time** describes when a claim is stated to hold in the represented world. **Assignment valid time**, when explicitly established, describes when the representation-to-referent mapping itself is supported as holding. **Observation time** describes when a source was captured or a system output was produced. The end of an assertion's validity does not, by itself, end the assignment of the representation containing that assertion. Conversely, a continuing assignment does not make an expired assertion current. Later retrieval of an old profile does not make the old assertion current, and a newly observed page may describe an earlier period.

Where assignments remain uncertain, metric results should be calculated for explicitly declared assignment scenarios or hypotheses. The analysis should retain alternative assignments and report whether the interpretation changes when a disputed representation is included, excluded, or assigned to another referent. An unresolved assignment must not silently become a confirmed identity link.
## 3. Measurement architecture

### 3.1 Metric value, metric configuration, and execution configuration

DIO-MF distinguishes three objects that are often conflated:

**Metric value.** A scalar or aggregate output that summarizes an observation under a defined procedure. It may be convenient to report, but it is not a sufficient representation of the observation.

**Metric configuration.** The underlying evidence and structure relevant to interpreting the output. Depending on the metric, this may include element-level values, pairwise matrices, probability distributions, ranked result lists, graph snapshots, cluster memberships, conflict labels, missingness states, or per-source contributions.

**Execution configuration.** The conditions under which the observation was produced: model and software versions, embedding space, query design, candidate-generation procedure, preprocessing, normalization, graph construction, aggregation method, parameters, and runtime conditions.

This distinction is essential for comparison. A change in the metric value may result from a change in the observed entity representations, from a change in the representation sample, or from a change in the execution configuration. These causes should not be treated as equivalent.

### 3.2 Metrics and computational methods

A metric defines the phenomenon or construct to be observed and the interpretation that may reasonably be attached to its outputs. A computational method is a procedure used to generate or analyse those outputs. One method may support several metrics, and one metric may require several methods.

For example, cosine similarity is used in candidate specifications for semantic alignment and neighbourhood compatibility. Its mathematical operation is reusable, but the constructs and observations are not interchangeable. Shannon entropy is used to describe both candidate-entity distributions and neighbourhood category distributions; it does not make those distributions equivalent. Graph methods may describe node position or reachability, but neither result establishes intrinsic authority or trustworthiness.

This separation prevents a familiar methodological error: treating the use of an established mathematical operation as evidence that the metric construct itself is valid. A formula can be correctly implemented while the construct, input selection, or interpretation remains inadequately specified.

### 3.3 Multi-metric design without a composite score

The metrics in DIO-MF are complementary observations. They are not components of a universal weighted index, identity ranking, maturity scale, or single optimization target. A metric may expose a particular property while leaving other properties unobserved. Two metrics may share inputs, methods, or assumptions and therefore should not automatically be interpreted as independent evidence.

A multi-metric design is useful because different questions require different observations. Semantic alignment, retrieval success, category diversity, graph reachability, and cross-layer conflict cannot be treated as interchangeable manifestations of one latent quantity without a separate theoretical and empirical argument. DIO-MF therefore retains a profile of observations and their configurations rather than producing a single score.

The absence of a composite score is not a claim that aggregation is never useful. Aggregation may be appropriate within a metric when its construct and procedure justify it. The methodological restriction concerns the unsubstantiated combination of heterogeneous metrics into a universal value.

## 4. Metric catalogue and maturity

The initial DIO-MF catalogue contains twelve metric specifications. Their status labels describe specification maturity, not the quality of an entity or a ranking of the metrics.

| ID | Metric | Status | Primary observation |
|---|---|---|---|
| SCI | Semantic Coherence Index | `candidate` | Pairwise semantic alignment among selected representations |
| DE | Disambiguation Entropy | `candidate` | Concentration or dispersion of candidate-entity probabilities |
| GAS | Graph Authority Score | `operationalization_required` | Graph-relative position and influence |
| IC | Invariance Coefficient | `operationalization_required` | Stability of extracted identity elements under controlled input variation |
| LCD | Local Cluster Density | `operationalization_required` | Geometric compactness and graph density, reported separately |
| PPR | Personalized PageRank Reachability | `candidate` | Graph reachability relative to a declared seed distribution |
| NMC | Neighborhood Message Coherence | `candidate` | Semantic compatibility between a target representation and an aggregated graph neighbourhood |
| ERQ | Entity Retrieval Quality | `candidate` | Retrieval performance against relevance judgements |
| CLC | Cross-Layer Consistency | `operationalization_required` | Agreement, complementarity, conflict, or unresolved mismatch across layers |
| ABI | Attention Binding Indicator | `experimental` | Model-internal attention patterns under a controlled experiment |
| NME | Neighborhood Message Entropy | `candidate` | Diversity or concentration of neighbourhood categories |
| LCov | Layer Coverage | `operationalization_required` | Coverage of a declared reference set across representation layers |

Six records are classified as candidates, five require further operationalization, and one is experimental. No metric in this initial catalogue is classified as operational or validated for a declared scope. This is a material limitation of the current release and must remain visible wherever the catalogue is presented.

### 4.1 Candidate specifications

**Semantic Coherence Index (SCI).** SCI estimates semantic alignment among a declared set of representations using pairwise cosine similarities:

`SCI=\frac{2}{n(n-1)}\sum_{i<j}\operatorname{cosim}(z_i,z_j)`

*Mean pairwise cosine similarity across n representation embeddings.*

The pairwise matrix is a primary observation output; the mean is an aggregate description. A mean can hide subgroups, outliers, and materially different pair patterns. The appropriateness of cosine similarity itself depends on the embedding representation and evaluation context; it should not be treated as a representation-independent semantic measure (Zhelezniak et al., 2019). The embeddings must belong to a declared compatible vector space. Similarity does not establish factual agreement, truth, completeness, authority, or legitimacy. Cross-language and cross-model comparisons require explicit compatibility evidence.

**Disambiguation Entropy (DE).** DE describes the distribution of probability mass among candidate entities:

`H(X)=-\sum_{i=1}^{k}p(x_i)\log_2p(x_i),\quad DE_{\mathrm{norm}}=\frac{H(X)}{\log_2 k}`

*Shannon entropy of the candidate distribution, optionally normalized by log2(k) when k > 1.*

The candidate-generation process and probability calibration are part of the observation. Normalized entropy is undefined for a single-candidate set; this case must be represented explicitly. Entropy describes distribution shape, not whether the leading candidate is correct or whether probabilities are calibrated (Shannon, 1948).

**Personalized PageRank Reachability (PPR).** PPR describes graph reachability relative to an explicitly declared seed or restart distribution:

`r=\alpha P^{\mathsf T}r+(1-\alpha)v`

*Personalized PageRank stationary distribution with restart distribution v and damping parameter alpha.*

The graph snapshot, transition rules, edge weights, seed-set rationale, and handling of dangling nodes are part of the measurement context. A high score is conditional on those choices (Brin & Page, 1998; Page et al., 1999). It does not establish intrinsic trustworthiness or authority.

**Neighborhood Message Coherence (NMC).** NMC estimates semantic compatibility between a canonical entity representation and an aggregate representation of its declared graph neighbourhood:

`NMC=\operatorname{cosim}\left(z_e,\operatorname{Agg}\{w_jz_j:j\in N(e)\}\right)`

*Cosine similarity between a canonical entity embedding and a declared aggregation of weighted neighborhood embeddings.*

The neighbourhood boundary, relation types, weights, embedding construction, and aggregation function must be declared and versioned. Agreement among neighbours is not proof of truth, and the relevance or quality of neighbours cannot be assumed to be equal.

**Entity Retrieval Quality (ERQ).** ERQ evaluates ranked retrieval results against explicit relevance judgements. Two candidate measures are:

`\operatorname{Hit@k}(q)=\mathbb{1}[\operatorname{rank}_q\leq k],\quad \operatorname{MRR}=\frac{1}{|Q|}\sum_{q\in Q}\frac{1}{\operatorname{rank}_q}`

*Hit@k and Mean Reciprocal Rank over a declared query set.*

The evaluation requires a declared query set, ranked result lists, ground-truth identifiers or relevance judgements, and a stated policy for queries with no relevant result. Confidence scores alone are not ground truth. Reported performance is bounded by the query and relevance-judgement scope.

**Neighborhood Message Entropy (NME).** NME describes diversity or concentration in a declared distribution of neighbourhood categories:

`NME=-\sum_{i=1}^{k}p(c_i)\log_2p(c_i)`

*Shannon entropy over a declared distribution of neighbor or relation categories.*

The category taxonomy, assignment procedure, and neighbourhood boundary determine the distribution. Higher entropy is not universally better; it does not indicate the relevance, accuracy, or quality of the represented neighbours. Raw and normalized entropy must not be conflated.

### 4.2 Specifications requiring further operationalization

**Graph Authority Score (GAS).** GAS is currently a candidate family of graph-position measures, not one fixed scalar metric. Eigenvector centrality and graph neural network message passing are possible approaches. ***No single operational formula is fixed for GAS in this version.*** Its graph boundary, directed and typed edges, edge weights, provenance, disconnected components, and intended output family remain to be specified. “Authority” in the name must not be interpreted as intrinsic authority, truth, trustworthiness, or legitimacy.

**Invariance Coefficient (IC).** IC examines the stability of extracted identity elements across semantically equivalent prompt or query variants. Its candidate transformation is:

`IC=\frac{1}{1+D_{\mathrm{out}}}`

*A possible bounded transformation of an explicitly defined output-distance aggregate; D_out is not operationally fixed.*

The semantic-equivalence criteria, variant-generation procedure, output representation, distance function, aggregation, and treatment of decoding variability require a controlled protocol. The formula is illustrative; it does not make the underlying output distance operationally defined.

**Local Cluster Density (LCD).** LCD currently contains two distinct views:

`D_{\mathrm{geo}}(C)=\frac{2}{m(m-1)}\sum_{i<j}d(z_i,z_j),\quad \rho(C)=\frac{2|E_C|}{m(m-1)}`

*Mean pairwise within-cluster distance and undirected simple-graph density, reported separately.*

The geometric expression is a mean distance: lower values indicate tighter geometric concentration under the chosen distance, whereas higher graph density indicates more edges among cluster members. These are different properties with different directions and assumptions. They must be reported separately; the current specification does not define a blended LCD scalar. The graph-density expression assumes an undirected simple graph without self-loops.

**Cross-Layer Consistency (CLC).** CLC examines relationships among corresponding assertions across structural, narrative, and relational layers. Its candidate weighted aggregation is:

`CLC=\frac{\sum_{(i,j)\in A}w_{ij}I(c_{ij})}{\sum_{(i,j)\in A}w_{ij}}`

*Candidate weighted aggregate over corresponding assertion pairs; correspondence and consistency rules remain to be specified.*

The assertion-matching procedure, conflict taxonomy, partial consistency, missing evidence, weighting, and treatment of unresolved cases remain open. A high aggregate must not hide a consequential contradiction. The underlying assertions, pairwise correspondences, conflict labels, and unknown states should remain inspectable.

**Layer Coverage (LCov).** LCov describes the observed coverage of a declared reference set:

`LCov=\frac{\sum_{i=1}^{n}w_iI_i}{\sum_{i=1}^{n}w_i}`

*Weighted coverage of a declared reference set, scoped to a research design.*

The reference set must be specific to the entity type, research question, or comparison design. It is not a universal checklist of identity completeness. Absent, unknown, not applicable, and not observed must remain distinct, and coverage by layer should remain inspectable.

### 4.3 Experimental specification

**Attention Binding Indicator (ABI).** ABI concerns model-internal attention distributions associated with declared identity-bearing tokens or spans. No general-purpose operational equation is defined for ABI in this version. The construct is experimental and architecture-dependent. Attention weights must not be treated as direct evidence of causal importance, understanding, truth, or identity salience. ABI should not be used as a general-purpose identity metric unless a controlled task, extraction method, construct argument, and reproducibility assessment are first established.

## 5. Cross-Metric Pattern Analysis

Cross-Metric Pattern Analysis (CMPA) is a proposed analytical procedure for examining recurring or interacting configurations across metric outputs. It is not a thirteenth metric, a ranking mechanism, or a composite score. The term alone does not define a reproducible method; this section specifies a first, deliberately modest protocol.

CMPA does not claim that a domain-specific linkage procedure is impossible with ordinary tables, a database, or a provenance graph. A skilled analyst could inspect complete component outputs and manually reconstruct many of the same relationships. The proposed contribution is to define a repeatable unit of analysis, explicit linking keys, temporal and lineage rules, and a traceable output so that a diagnosis can be reconstructed and challenged by another analyst.

### 5.1 What CMPA relates

CMPA relates metric observations through the evidence objects they actually share. These may include representation identifiers, assertion identifiers, pair identifiers, query identifiers, assignment hypotheses, source-lineage identifiers, or a declared temporal interval. A shared entity label alone is insufficient: one referent can have many representations, assertions, versions, and queries, while one representation can contain many assertions.

Potential relationships include:

- co-occurring elements or relations across metric configurations;
- recurring combinations of observations;
- associations among metric outputs or their underlying variables;
- clusters of entities or representations with similar configuration patterns;
- deviations and outliers obscured by aggregate values;
- source-lineage dependence that makes apparently multiple items non-independent;
- temporal sequences that distinguish a legitimate change from a contradiction;
- alternative assignment scenarios that change a metric configuration or its interpretation.

CMPA findings remain descriptive or hypothesis-generating unless supported by a separate confirmatory design. Correlation, co-occurrence, and shared provenance do not establish causality.

### 5.2 A provisional CMPA protocol

The following protocol is proposed for a bounded study. It should be treated as a specification candidate, not as an already validated or standardized procedure.

**Step 1 — Declare the analysis case and unit.**  
Create a `case_id` and declare the question, target referent or referent hypotheses, observation window, source scope, and intended inference. The base unit is an **evidence-bearing assertion instance within a representation and an assignment hypothesis**. Pairwise metric outputs remain their own observation types; they are not expanded into all possible combinations.

**Step 2 — Preserve referent and assignment uncertainty.**  
Represent referents independently of representations. Store each representation-to-referent assignment as a separate record with its status, evidence, recording time, and adjudication basis. Add an assignment-level valid-time interval only when evidence independently bounds the mapping itself; do not inherit an interval from an assertion contained in the representation. Keep system-produced clusters or rankings in a separate observer-output record. Never use a resolver's own output as the sole reference label for evaluating that resolver.

**Step 3 — Normalize observation identifiers, not the underlying claims.**  
Each metric result receives a `metric_observation_id` and a `metric_configuration_id`. The following typed keys are retained where relevant:

| Observation type | Required linkage fields |
|---|---|
| Representation | `case_id`, `representation_id`, `source_id`, `source_lineage_id`, `observed_at` |
| Assignment hypothesis | `assignment_hypothesis_id`, `representation_id`, `referent_hypothesis_id`, `assignment_state`, `evidence_refs`; optional assignment-level `valid_from` and `valid_to` only when independently evidenced |
| Assertion | `assertion_id`, `representation_id`, `assignment_hypothesis_id`, `referent_hypothesis_id` (resolved from the assignment record), `predicate_id`, `value`, `layer`, assertion-level `valid_from` and `valid_to`, `source_lineage_id`, `evidence_refs` |
| SCI pair | `pair_id`, `left_representation_id`, `right_representation_id`, `metric_observation_id` |
| DE candidate distribution | `query_id`, `candidate_set_id`, `candidate_assignment_hypothesis_ids` (or explicitly resolved referent candidates), `probabilities`, `candidate_generation_id` |
| ERQ result | `query_id`, `ranked_representation_ids`, `judgement_set_id`, `relevance_judgements` |
| CLC assertion pair | `correspondence_id`, `left_assertion_id`, `right_assertion_id`, `annotation_state`, `evidence_refs`; each assertion must carry `layer` and the same `assignment_hypothesis_id` for an identity-level pair |
| Execution provenance | `model_version`, `method_version`, `parameters`, `normalization`, `run_id`, `observed_at` |

Exact field names are illustrative conventions for this protocol; their semantics and cardinality must be defined by an implementation schema. Where the same `valid_from` and `valid_to` property names are used on different record types, their scope is determined by the record type: assignment-level dates apply only to the mapping, while assertion-level dates apply only to the claim. Neither interval is inherited from the other. The key rule is that pair-level, assertion-level, query-level, and source-lineage relationships must remain explicit.

**Step 4 — Link only on declared relationships.**  
Use `representation_id` to attach an observation to a source object; resolve its assignment only through the referenced `assignment_hypothesis_id`; use `assertion_id` for assertion-level joins; and use `query_id` for candidate distributions, ranked representation results, and relevance judgements. Source lineage is joined only through explicit lineage records and evidenced derivation edges. A referent hypothesis may group observations only through its assignment record and while preserving the assignment state. Do not join assertion rows directly on a free-text or inferred referent label, and do not generate a Cartesian product of every pair sharing a referent identifier. Every join rule must state cardinality, temporal condition, uncertainty condition, evidence requirement, and expected unmatched cases.

**Step 5 — Apply temporal rules.**  
Keep assertion valid time, any independently established assignment valid time, and observation time separate. Each assertion must refer to a concrete assignment hypothesis; a referent hypothesis is derived through that assignment, not copied as an unqualified identity label. Evaluate an assignment interval only as a property of the representation-to-referent mapping and only when mapping-specific evidence supports it. Do not infer that an assignment expires when one assertion in the representation expires. Equally, an assignment that remains confirmed does not extend the validity of any assertion it contains. For two assertions about the same predicate and independently confirmed referent hypothesis at the relevant temporal scope, first collapse adjudicated cross-layer correspondences to one canonical proposition, then classify relationships between propositions using their assertion-valid intervals and the declared context. This prevents one structural/narrative pair from multiplying into several nominally independent temporal comparisons. Non-overlapping assertion-valid intervals may indicate succession rather than conflict. Overlapping but incompatible assertions may be candidate conflicts; they still require assessment of scope, source reliability, and assertion correspondence. If referent assignment is candidate or disputed, the identity-level relation remains unresolved even when the source-level statements can be compared.

**Step 6 — Inspect source lineage and dependence.**  
Group copied, syndicated, mirrored, or otherwise derivative sources by a declared `source_lineage_id` when the dependency is evidenced. Report both the original observation set and a lineage-collapsed sensitivity analysis where duplication could materially affect the result. Do not assume that different URLs, citations, agents, or documents constitute independent evidence. Conversely, shared provenance is not automatically a defect; its relevance depends on the inference being made.

**Step 7 — Preserve unresolved and missing states.**  
Unmatched assertions, unknown validity, disputed assignments, missing judgements, and absent sources remain explicit. They must not be silently dropped from an aggregate denominator. If a metric specification has not defined treatment for such cases, CMPA reports the unresolved state rather than inventing a metric value.

**Step 8 — Produce a traceable configuration diagnosis.**  
The output is a set of linked records or an evidence graph that includes: the observed pattern; the metric configurations involved; assignment hypotheses and their states; the source lineage and time intervals; alternative scenarios; the interpretation hypothesis; the additional evidence needed; and an explicit statement of what does not follow. A reader must be able to trace every diagnosis back to its contributing observations and source records.

### 5.3 Comparability and dependence

Metric outputs should not be compared merely because they share a numeric scale. A valid comparison requires attention to entity and representation scope, source coverage, time window, language, model and method versions, normalization, parameters, and ground-truth or relevance-judgement procedures.

Metrics may share inputs, embeddings, graph structures, candidate sets, sources, or preprocessing steps. An apparent relationship between two outputs may therefore arise from shared evidence or shared methodological assumptions rather than an independent relationship between the observed properties. CMPA should expose these dependencies rather than count each derived record as a separate confirmation.

Exploratory pattern discovery must be distinguished from confirmatory analysis. Where many metrics, entities, or configurations are examined, the analysis should declare its comparison family, account for multiple testing where relevant, and retain decisions made before results were interpreted. Normalization is not an automatic solution to incompatible constructs or observation contexts.

### 5.4 What CMPA adds beyond scores and ordinary disaggregated reports

The three reporting conditions in the demonstration use **the identical evidence bundle**: the same resolver cluster, assignment hypotheses and evidence, source-lineage records, assertion-layer annotations, valid-time intervals, relevance judgements, and metric outputs. The modes do not differ in the facts available to them. They differ only in which parts are rendered and whether a shared, declared set of joins is executed.

| Reporting condition | Facts supplied | Procedure/output | Interpretation boundary |
|---|---|---|---|
| **Aggregate-only** | Same complete evidence bundle as the other modes | Shows aggregate SCI, DE, and ERQ values; no typed evidence joins are rendered | The scalar summaries do not encode which records, assignments, source lineages, assertions, or time intervals produced them. |
| **Ordinary disaggregated reporting** | Same complete evidence bundle, including all IDs, evidence refs, assignment states, provenance edges, layer annotations, and query judgements | Presents the complete component reports separately; no common CMPA join rules are run | An expert can inspect the same facts and may manually derive the same diagnosis. The diagnosis is not emitted through a predeclared, mechanically repeatable linkage procedure. |
| **CMPA-linked configuration** | Exactly the same complete evidence bundle; no additional evidence is supplied | Applies declared joins using assignment, representation, assertion, query, correspondence, and lineage identifiers; emits diagnostic records and rule/evidence trace | The proposed contribution is a repeatable, auditable diagnosis record and explicit sensitivity to evidence removal—not privileged access to otherwise unavailable facts. |

The `input_facts_sha256` reported by the reproduction script is identical across the three modes for a given scenario. This is an explicit fairness check. CMPA does not prove that structured linkage is more accurate than a careful expert's inspection of the full disaggregated records. Whether it improves inter-analyst agreement, time, or diagnostic accuracy remains an empirical question. Its current claim is narrower: it operationalizes a reusable linkage and decision protocol whose joins and non-inferences can be inspected and reproduced.

### 5.5 Worked synthetic demonstration: two namesakes, a temporal change, and duplicated evidence

This versioned synthetic demonstration tests the protocol rather than merely illustrating metric arithmetic. All names, referent identifiers, sources, affiliations, embeddings, probabilities, judgements, and resolver outputs are fictional. The fixed fixtures, reproduction script, complete expected diagnostic records, README, and SHA-256 manifest are distributed together as **DIO-MF CMPA Demonstration 1.0.3**. The accompanying working-package ZIP contains the complete reproducibility payload and SHA-256 manifest. The versioned package is archived at [the commit-pinned demonstration directory](https://github.com/dan-beranek/dio-measurement-framework/tree/4ab512f5c9bf933d4a315da0bca0bcf084d6b6c0/demonstrations/cmpa-case-002/v1.0.3/).

**Scenario and shared inputs.** Two fictional people share the name “Alex Novak”. Within this synthetic fixture, `REF-A` and `REF-B` are stipulated to denote two different fictional people; `REF-A` was affiliated with North Research Institute through 2024-12-31 and with South University from 2025-01-01. The old profile for A has two derivative copies. A resolver places all five representations in `CLUSTER-17` in both scenarios. The same embeddings, candidate probabilities, ranked representation list, query definition, relevance judgements, assertion content and assertion-valid-time intervals, and source-lineage edges are used in both scenarios. The fixture's different referent IDs are not offered as evidence of real-world distinctness: in real data, two unequal IDs alone do not establish that they denote different people.

**Assignment and assertion model.** Every assertion references a concrete `assignment_hypothesis_id`. The assignment record supplies the referent hypothesis and its state. This avoids the ambiguous join `assertion.referent_id = referent.id`, which cannot express whether the referent label was confirmed, candidate, or disputed. `ASG-A-OLD` and `ASG-A-CURRENT` both resolve to independently established `REF-A`; the two copy assignments are candidates based on derivation evidence only. The temporal interpretation requires the `ASG-A-OLD` mapping to remain independently supported after the North affiliation assertion expires: the assertion's end date does not end the representation-to-referent assignment. As of the query date, 2025-02-01, the old representation can still be attributed to `REF-A`, but its North affiliation assertion is no longer current and therefore does not satisfy the query's South University criterion. Any assignment-level expiry would require separate evidence about the mapping itself. In the positive fixture, `ASG-B-CURRENT` resolves to `REF-B` through independent evidence `EV-B-INDEPENDENT-ANCHOR`. In the negative fixture, it points only to `HYP-B-UNRESOLVED`, has state `disputed`, and has no independent identity anchor. The resolver output `EV-RESOLVER-CLUSTER-17` is explicitly marked as an observer output and cannot serve as reference evidence for its own evaluation.

**Assignment-time and assertion-time regression.** Demonstration 1.0.3 removes assignment-level `valid_from` and `valid_to` from all four A assignments—`ASG-A-OLD`, `ASG-A-COPY-1`, `ASG-A-COPY-2`, and `ASG-A-CURRENT`—in the positive, negative, and missing-mapping fixtures. The available evidence does not establish independent temporal bounds for any of these representation-to-referent mappings: the old and current A assignments rely on the independent synthetic identity anchor, while the two copy assignments remain candidates based only on source-lineage derivation. The claim intervals remain on the assertions themselves: the two North Research Institute assertions end on 2024-12-31, and the two South University assertions begin on 2025-01-01. At the declared query date, 2025-02-01, `REP-A-OLD` and its source-lineage copies do not supply a current South University affiliation; `REP-A-CURRENT` does. The regression executes against all three fixtures and checks each of the four A assignment records, their representation pointers and evidence basis, the expired historical claims, and the current South affiliation. Assignment records' `recorded_at` values (2025-02-02T10:00:00Z) post-date the query context; they are retrospective adjudication metadata, not information represented as available to the retrieval system on 2025-02-01. This keeps assignment identity, assertion validity, and recording time separate.

The structural/narrative assertion correspondences are explicit. Each pair is bound to the same representation and assignment hypothesis, uses different layer labels, and must have matching predicate and valid-time intervals. The temporal join first reduces each adjudicated pair to one canonical proposition, preventing pair multiplication. For example, `PAIR-A-CURRENT-STRUCT-NARR` links `ASSERT-A-CURRENT-STRUCT` and `ASSERT-A-CURRENT-NARR`, both attached to `ASG-A-CURRENT`, with layers `structural` and `narrative`, the same predicate, value, and validity interval. `PAIR-A-OLD-STRUCT-NARR` does the same for the old profile. The B pair remains source-level evidence in both scenarios, but the identity-level CLC interpretation is unresolved in the negative scenario because its assignment is disputed. This is an actual cross-layer correspondence test; the North-to-South succession is analysed separately as a temporal relation, not mislabeled as CLC.

**Metric arithmetic (held constant in both scenarios).** The five synthetic embeddings yield mean pairwise cosine similarity **SCI = 0.78**. Collapsing the two derivative copies to one source-lineage representative yields **SCI = 0.6667** for old A, current A, and current B. Excluding the B candidate and comparing only old and current A yields **SCI = 0.8**. The query's candidate distribution over assignment hypotheses is `ASG-B-CURRENT = 0.95` and `ASG-A-CURRENT = 0.05`, giving normalized **DE = 0.2864**. In the negative evidence state, B remains a high-probability candidate hypothesis but its referent assignment is disputed; the probability is not evidence that B is a confirmed, distinct person. The ERQ query is defined precisely as: *retrieve a representation that evidences a current affiliation with South University as of 2025-02-01*. ERQ ranks **representations**, not referent labels: `REP-B-CURRENT` is rank 1 and `REP-A-CURRENT` rank 2. Relevance judgements are based on whether the representation meets the query's current South University affiliation criterion, not on whether B has been independently proven to be a different person. Thus `Hit@1 = 0`, `Hit@2 = 1`, and **MRR = 0.5** for the predeclared, completely judged one-query set in both scenarios. The old A representation is not considered relevant to this *current affiliation* query merely because it has the correct referent.

**A cross-metric diagnostic linking the DE candidate distribution to ERQ relevance.** The example now demonstrates a diagnosis that depends on joining outputs from two metrics. DE identifies `ASG-B-CURRENT` as the system-preferred candidate (`p = 0.95`; normalized entropy `0.2864`). The assignment record explicitly maps that hypothesis to `REP-B-CURRENT`; ERQ ranks that representation first but judges it irrelevant to the declared query (`rank = 1`, relevance `0`). The lower-probability `ASG-A-CURRENT` (`p = 0.05`) maps to `REP-A-CURRENT`, which ERQ ranks second and judges relevant (`rank = 2`, relevance `1`). The orders do not contradict one another: the highest-probability candidate corresponds to the first-ranked representation, so this is not a rank-discordance diagnosis. The mismatch is between the system's preferred candidate and the independently adjudicated relevance of its result for the query. The rule is therefore named `CMPA-RULE-06-TOP-CANDIDATE-RELEVANCE-MISMATCH` and emits `CMPA-DIAG-DE-ERQ-TOP-CANDIDATE-RELEVANCE-MISMATCH = supported`. Its typed join is `candidate_probability_distribution.assignment_hypothesis_id → assignment_hypothesis.representation_id → representation.assignment_hypothesis_id → ERQ.ranked_result_representation_id`; `query_id` alone is not used as the join key. The rule evaluates the unique highest-probability candidate, its explicit candidate-to-representation mapping, the representation's presence in the ERQ result list, and its adjudicated relevance. The probability order identifies the system-preferred candidate; DE entropy (`0.2864`) only describes distribution shape and does not determine the relevance diagnosis. The output retains the distribution values and the representation's ERQ rank as context. It does not claim that DE causes ERQ, that the probabilities are calibrated, or that the dominant candidate is a false real-world identity. In the negative evidence state, the same top-candidate relevance mismatch remains supported while B's identity assignment is explicitly `disputed`.

**Positive case: the distinct referent is independently established.** The fixture contains independent evidence for both assignments: `EV-A-INDEPENDENT-ANCHOR` supports A, while `EV-B-INDEPENDENT-ANCHOR` is a synthetic persistent identifier that independently establishes B as distinct from A. The distinction is therefore supported by fixture evidence, not by unequal referent IDs alone. The executable rule checks that two or more confirmed assignment hypotheses in the resolver cluster point to different referent hypotheses and each is supported by evidence explicitly marked `independent_of_resolver`. It emits a `referent_merge` diagnostic with status `supported`. It also detects the source lineage, the legitimate A affiliation transition, and cross-layer correspondences for A and B.

**Negative evidence state: the distinct-referent claim is unresolved.** The negative fixture is a second, fully specified and internally consistent evidence state—not a claim that the script mechanically derives an adjudication by deleting one evidence item. Relative to the positive fixture, it omits `EV-B-INDEPENDENT-ANCHOR` and explicitly records the corresponding adjudication consequences: `ASG-B-CURRENT` changes from `confirmed` / `REF-B` / anchor-backed to `disputed` / `HYP-B-UNRESOLVED` / no anchor; assertions attached to that assignment use the unresolved hypothesis. The reproduction script validates that these are the declared differences and that the remaining assertion content, observations, metric inputs, source-lineage edges, time intervals, and resolver cluster are held constant. The same join rule emits `referent_merge = unresolved`, not `supported`. Source lineage remains `detected`; A's temporal change remains `supported`; the B cross-layer pair becomes unresolved at the identity level. The contrast is therefore a comparison of two consistent evidence states, not a single-variable causal ablation.

**Reproduced diagnostic records.** The script emits the pairwise SCI matrix, candidate-assignment probability distribution, and structured diagnostic records with a rule identifier, a status, linked observation identifiers, evidence references, and a non-inference boundary. The following table summarises all three cases; the full records and all evidence IDs are in the expected-output JSON:

| Diagnostic | Positive fixture | Negative fixture | Missing-mapping fixture | Evidence refs (examples) |
|---|---|---|---|---|
| Resolver referent merge | `supported` | `unresolved` | `supported` | `EV-RESOLVER-CLUSTER-17`, `EV-A-INDEPENDENT-ANCHOR`, and, positive only, `EV-B-INDEPENDENT-ANCHOR` |
| Old profile source lineage | `detected` | `detected` | `detected` | `EV-COPY-1-DERIVATION`, `EV-COPY-2-DERIVATION` |
| A affiliation temporal change | `supported` | `supported` | `supported` | `EV-A-OLD-STRUCT`, `EV-A-CURRENT-STRUCT`, `EV-A-INDEPENDENT-ANCHOR` |
| A structural/narrative CLC pair | `consistent` | `consistent` | `consistent` | `EV-PAIR-A-CURRENT`, `EV-A-CURRENT-STRUCT`, `EV-A-CURRENT-NARR` |
| B structural/narrative CLC pair | `consistent` | `unresolved` | `consistent` | `EV-PAIR-B-CURRENT`, `EV-B-CURRENT-STRUCT`, `EV-B-CURRENT-NARR`; identity assignment is disputed only in the negative evidence state |
| ERQ query-specific result | `rank_miss_at_1` | `rank_miss_at_1` | `rank_miss_at_1` | `EV-QUERY-SPEC`, `EV-QUERY-JUDGEMENTS`, `EV-A-CURRENT-STRUCT`, `EV-B-CURRENT-STRUCT` |
| **DE–ERQ top-candidate relevance mismatch** | `supported` | `supported` | `unresolved` | `EV-DE-CANDIDATE-DISTRIBUTION`, `EV-QUERY-JUDGEMENTS`, `EV-A-CURRENT-STRUCT`, `EV-B-CURRENT-STRUCT` |

A third **missing-mapping regression case** preserves the same DE probabilities, normalized entropy, ERQ ranked representation IDs, relevance judgements, metric scores and query-specific ERQ result, but removes only `ASG-B-CURRENT.representation_id`. It deliberately retains the reverse `REP-B-CURRENT.assignment_hypothesis_id` pointer. The rule does not infer a candidate-to-representation map from that reverse pointer: the top-candidate relevance diagnosis must return `unresolved`, with `top_candidate_has_no_declared_candidate_to_representation_mapping`. This isolates the required forward mapping edge while holding scores and rank order constant.

The paired-state test verifies that metric outputs (including the full pairwise SCI matrix and candidate probabilities), ranked representation results, query-specific ERQ result, DE–ERQ top-candidate relevance mismatch, and resolver cluster membership remain exactly the same while the referent-merge diagnosis differs (`supported` versus `unresolved`). For the positive/negative pair, the script checks the declared evidence-state delta; it does not pretend the adjudication change is calculated from anchor deletion alone. For the third case, it checks that only the candidate-side mapping edge is missing while metric outputs and ranked results are unchanged. It asserts the expected SCI, DE, Hit@k, and MRR values and verifies the DE-to-representation join, relevance judgements, and cross-metric rule conditions. Crucially, default execution compares **the complete ordered diagnostic-record arrays** for all three scenarios against the shipped golden expected-output JSON, field by field—including every `evidence_refs`, linked identifier, rule ID, and non-inference statement. A changed or missing evidence reference causes a test failure even when the status and metric scores remain unchanged. Reproduce from the package directory with exactly:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.3.py
```

Only the Python standard library is required.

**Comparison of the three reporting conditions.** Each mode receives the same `input_facts_sha256`, verified by the script. Aggregate-only reporting shows the values but not the evidence relations. Ordinary disaggregated reporting receives all the same detailed facts—including assignment hypotheses, their evidence, source lineage, validity intervals, layer annotations, and query judgements—and an expert can manually derive the same conclusion. CMPA performs the declared joins and returns a structured diagnosis with `evidence_refs`, rule IDs, unresolved states, and non-inferences. The example therefore demonstrates procedural repeatability and evidence-sensitive abstention, not the superiority of CMPA over an expert reading a complete set of component reports.

**Outcome-based DIO/ODI interpretation.** Neither fixture automatically assigns a canonical DIO/ODI failure mode. If a downstream system reconstructs the two independently established referents as one working identity in the positive case, the resulting outcome may qualify as **Merge Failure**. If a query intended for A is answered with B, it may qualify as **Entity Substitution**. A retrieval miss alone is not **Entity Omission**; the DIO/ODI mapping requires sufficient grounds within the observation domain and the failure to produce the relevant reconstruction. The old/new affiliation difference alone is not **Temporal Discontinuity**; that concept becomes relevant only if the resulting reconstruction fails to preserve continuity across legitimate transformation. In the negative fixture, the resolver cluster alone is insufficient to confirm Merge Failure because the independent evidence distinguishing B has been removed.

The three JSON fixtures (positive, negative, and missing-mapping regression), reproduction script, golden expected diagnostic output, README, and SHA-256 manifest are distributed as CMPA demonstration package version `1.0.3`. The fixtures are synthetic and provide no empirical validation of the metrics, of CMPA's superiority, of probability calibration, of any universal DE concentration cut-off, or of inter-analyst reliability.

## 6. Research and optimization orientations

DIO-MF supports two orientations that share the same observation architecture but ask different questions.

### 6.1 Research orientation

Research investigates which identity elements, relations, and configurations occur; how they are distributed; which patterns recur; and which components appear to be structurally or semantically important within the declared observation scope. The aim is to describe and explain observed configurations, including deviations and uncertainty.

A finding that an element recurs across several representations is not automatically evidence that the element is accurate or causally important. “Load-bearing” should be treated as a research hypothesis until supported by an appropriate design, comparison, or intervention study.

### 6.2 Optimization orientation

Optimization uses observed gaps, underrepresented elements, or recurring conflicts to formulate hypotheses about possible additions or interventions. An observed gap does not itself prove a deficiency, and a metric value does not prescribe an action. The relevance of a proposed change depends on the entity type, audience, intended system, source ecology, and objective.

A defensible optimization cycle is therefore:

1. document the baseline representations, metric configurations, and provenance;
2. formulate an explicit intervention hypothesis from an observed pattern or gap;
3. document the proposed intervention and the expected change;
4. collect a subsequent observation under a sufficiently comparable protocol;
5. assess whether the anticipated change occurred and consider alternative explanations.

This cycle does not establish causality merely because a value changed after an intervention. Without a suitable comparison design, the result remains an observed before-and-after difference. A diagnostic observation also does not by itself authorize a durable entity merge, identifier reassignment, record overwrite, or other irreversible change. Such actions require a separately defined evidence threshold, authority, and review process.

## 7. Provenance, reproducibility, and temporal analysis

An observation is interpretable only if its context can be reconstructed. DIO-MF therefore treats provenance as part of the metric configuration, not as optional administrative metadata.

A metric observation should retain, where applicable:

- entity and representation identifiers;
- source identifiers, source URLs, capture timestamps, and access conditions;
- the observation period and source-selection rules;
- original and normalized content references;
- extraction, deduplication, and transformation procedures;
- metric and method identifiers and versions;
- model, tokenizer, embedding, index, and software versions;
- parameter values, thresholds, weights, and aggregation choices;
- intermediate outputs, exclusions, missingness states, and exceptions;
- the final metric value and the data from which it was derived.

This is consistent with the broader emphasis on findable, accessible, interoperable, and reusable research data, including the need for detailed metadata and provenance (Wilkinson et al., 2016). The purpose in DIO-MF is practical as well as archival: it enables an analyst to distinguish a changed entity representation from a changed observation procedure.

Longitudinal comparison is especially sensitive to such changes. A shift in an embedding model, search index, candidate-generation procedure, platform API, source coverage, or graph snapshot can alter outputs even when the underlying entity representations have not changed. A longitudinal study should therefore record methodological changes and, where possible, preserve an overlap or bridge procedure that allows their effects to be assessed.

## 8. Validation and evaluation agenda

The current DIO-MF catalogue is a set of specifications at different stages of development. A formula or a successful software implementation is not sufficient evidence that a metric measures the intended construct. Measurement validity concerns the interpretations and uses made from results, not merely the mechanical correctness of calculation. Work on unified and argument-based validity provides a useful foundation for structuring such warrants (Messick, 1995; Kane, 2001).

Validation must therefore be metric-specific and scope-specific. A general validation claim for “DIO-MF” would be too broad unless the constructs, intended inferences, entity types, populations, sources, and use conditions were clearly defined.

A future validation programme should include at least the following strands:

**Construct specification.** Define the phenomenon each metric is intended to observe, the unit of analysis, and the relationship between the construct and its operational indicators. Record alternative explanations and conditions under which the indicator may fail.

**Operationalization.** Fix inputs, sampling, annotation, transformations, parameters, missingness rules, aggregation, and output retention. Where multiple formulae or approaches remain possible, compare them explicitly rather than selecting one silently.

**Reliability and robustness.** Test repeatability across repeated observations, annotators where relevant, controlled input perturbations, and reasonable parameter changes. Identify sensitivity to language, source type, document length, graph boundary, candidate-generation process, and model version.

**Validity evidence.** Build an argument that the retained outputs support the intended interpretation. Depending on the metric, this may include content evidence, structural evidence, convergent and discriminant relationships, criterion comparisons, generalization across declared contexts, and consideration of consequences associated with using the result.

**Benchmarking.** Use reference datasets or expert-adjudicated judgements where appropriate. ERQ requires explicit relevance judgements or ground truth; CLC requires an assertion correspondence and conflict annotation protocol; DE requires a declared candidate-generation and probability-calibration procedure. Benchmark selection must be justified by the intended scope.

**Cross-metric evaluation.** Determine whether relationships among metrics are stable, interpretable, and not merely artefacts of shared inputs or procedures. Distinguish exploratory findings from pre-specified hypotheses and report negative or inconsistent results.

**Use evaluation.** Test whether optimization hypotheses derived from observations produce the expected outcomes under an appropriate research design. The effectiveness of an intervention must not be inferred from metric movement alone.

No such validation results are reported in this paper. No benchmark performance, sample size, predictive accuracy, causal effect, or intervention effectiveness is claimed.

Several edge cases also require explicit operational rules before the affected metrics can be deployed:

- **SCI:** for fewer than two eligible representations, the pairwise mean is undefined and should be reported as unavailable with an explicit reason, not as zero. Cosine similarity is undefined for a zero vector. Such pairs must be preserved as invalid or missing; any valid-pair aggregate must disclose its denominator and coverage. The cosine matrix is symmetric, so any description of asymmetric pairwise patterns should be removed or replaced with a reference to non-uniform pair relationships, outliers, and subgroups. Repeated or derivative copies should trigger a declared lineage-sensitivity analysis.
- **DE:** distinguish an empty candidate set, a single candidate (raw entropy is zero; normalized entropy is undefined), a candidate set that omits the independently known correct referent, and a task for which no corresponding referent exists. A low entropy value over an incorrect or incomplete candidate set is not successful disambiguation.
- **ERQ:** distinguish an empty ranked list, a judged query with no relevant result retrieved, an unjudged result, and a task with no corresponding referent. Predeclare the MRR query universe and denominator; a judged query with no relevant hit can contribute reciprocal rank zero, while unjudged queries and no-entity tasks are reported separately.
- **PPR:** describe the result as stationary score mass conditional on the declared restart distribution, graph snapshot, transition rules, and parameters. When the target node is also a seed, the restart term contributes mass directly; the score is not evidence of traversal-based support alone.
- **CLC:** retain the assertion correspondence map, validity intervals, source lineage, and unresolved pairs before calculating any aggregate. Publish the numerator, denominator, eligible-pair count, and excluded/unresolved count. A change in the denominator must not silently improve the score by removing difficult pairs.

## 9. Limitations and risks

DIO-MF remains a methodological draft. Its current limitations are substantive:

1. **Uneven maturity.** The twelve specifications do not have a common level of operational detail. Some are candidates, several require further operationalization, and ABI is experimental.
2. **Source selection.** Results depend on which representations are available and included. Incomplete or uneven source coverage can produce misleading impressions of absence or consistency.
3. **Model and method dependence.** Embedding, retrieval, disambiguation, and graph outputs depend on the models, indices, parameters, and procedures used.
4. **Construct ambiguity.** Terms such as coherence, authority, reachability, and consistency can invite stronger interpretations than the current operational definitions justify.
5. **Aggregation loss.** Scalar summaries may conceal outliers, contradictory assertions, uneven distributions, or category-specific behaviour. The underlying configuration must remain available.
6. **Cross-metric dependence.** Shared data and computational methods can create apparent associations. Multi-metric analysis does not automatically provide independent evidence.
7. **Comparability.** Cross-entity, cross-language, cross-platform, and longitudinal comparisons require explicit compatibility conditions.
8. **Consequential use.** A representation metric should not be used as a proxy for a person's worth, legitimacy, trustworthiness, or eligibility for consequential decisions without a separate and defensible validity and governance argument.

The catalogue should not be interpreted as a universal checklist. A missing element is not necessarily a defect; a diverse neighbourhood is not necessarily better than a concentrated one; a semantically consistent set of representations can still be factually wrong; and a graph-central node is not necessarily authoritative in any normative sense.

## 10. Position within the DIO/ODI research framework

DIO-MF is the measurement and analytical methodology branch within the broader Digital Identity Optimization (DIO) and Ontology of Digital Identity (ODI) research corpus. It uses the Reference Model as a conceptual and semantic foundation, but it does not replace that model or the broader DIO/ODI framework.

The distinction is important. DIO addresses the optimization of how digital entities are represented, recognized, connected, and interpreted across information systems. ODI provides the related theoretical, research, and knowledge-infrastructure layer. DIO-MF specifies how selected properties of digital identity representations may be observed and analysed. It is therefore a supporting methodology, not a synonym for DIO or ODI.

The [DIO/ODI Reference Vocabulary](https://vocab.danielberanek.cz/dio-odi/) and its derived [DIO Reconstruction Failure Modes × RAG Pipeline mapping](https://vocab.danielberanek.cz/mappings/rag-pipeline/) add an outcome-oriented diagnostic distinction. A technical symptom at a pipeline stage is not automatically a failure mode. The classification depends on the resulting reconstruction. The RAG application mapping explicitly states that a DIO failure mode is defined by the resulting reconstruction, not by the technical stage at which an upstream defect occurs. The following table is a **derived analytical bridge for this paper**, not an extension or modification of the canonical vocabulary.

| DIO-MF observation | Possible DIO/ODI hypothesis | Additional evidence required | What does not follow from the observation alone |
|---|---|---|---|
| ERQ returns no relevant result at a declared cut-off | Investigate retrieval failure; Entity Omission only if sufficient grounds were available but the relevant reconstruction was not produced | Query scope, judged relevant set, available evidence, retrieval logs, and resulting reconstruction | A retrieval miss alone is not Entity Omission |
| ERQ returns a distinct namesake for the intended referent | Entity Substitution, if the final reconstruction substitutes one referent for another | Independent referent evidence and the actual final reconstruction | A wrong candidate rank alone does not establish a DIO failure outcome |
| Two distinct referents are pooled into one reconstructed identity | Merge Failure | Evidence that both referents were distinct and were reconstructed as one referential identity | A shared cluster label or high similarity alone is not enough |
| Low SCI between representations | Investigate possible representational divergence; Semantic Fragmentation only if referential unity remains while identity-preserving semantic coherence is lost in the resulting reconstruction | Independent referent assignments, pair-level evidence, source lineage, and output-level reconstruction | Low SCI alone is not Semantic Fragmentation |
| Different affiliation assertions at non-overlapping valid times | Investigate a legitimate transformation; Temporal Discontinuity only if identity continuity across that transformation is not preserved | Valid-time intervals, observation times, referent assignments, and resulting reconstruction | A time-indexed change is not by itself a discontinuity or contradiction |
| Older representation dominates a current answer | Temporal Misalignment, if the referent is correct but the reconstructed state is temporally inappropriate | Current task context, source validity, retrieval ranking, and resulting answer | An old source being present is not itself Temporal Misalignment |
| Several records share one source lineage and dominate the evidence | Investigate source dependence; Reconstruction Capture may be relevant as a separate outcome-level lens if a small subset disproportionately dominates the final reconstruction | Source-lineage evidence, contribution to the final context, and resulting reconstruction | Multiple URLs or duplicate records do not by themselves establish a failure mode or Reconstruction Capture |

The Reference Vocabulary provides stable concept identifiers and definitions; the application mappings project those concepts into technical domains without changing their canonical definitions or hierarchy. DIO-MF metrics can provide observations that motivate further investigation of a possible failure mode, but the metric output does not assign that failure mode automatically. The classification remains an interpretation of the resulting reconstruction, supported by separate evidence.

This boundary also applies to optimization. Observations may justify an investigation or a reversible hypothesis test; they do not by themselves authorize a permanent merge, reassignment, or rewrite of identity records. The broader DIO/ODI commit-boundary work addresses a separate authorization question and should not be conflated with the measurement procedure described here.

The current Reference Model provides the vocabulary and conceptual relations on which the methodology can align its terms and machine-readable records. The methodological paper, in turn, makes explicit the observation logic and validation requirements for the metric specifications. These are complementary artefacts with different roles.

## 11. Conclusion

DIO-MF proposes a way to study digital identity representations without reducing them to a single score. Its central methodological move is to treat the configurations behind metric values as the primary object of observation and relationships among those configurations as a separate subject of research.

The initial architecture combines three representation layers, a catalogue of twelve metric specifications at different maturity levels, a distinction between metrics and computational methods, Cross-Metric Pattern Analysis, explicit research and optimization orientations, and a provenance-aware observation model. Its practical value will depend on whether these specifications can be operationalized, validated, and applied reproducibly within declared scopes.

The present paper does not claim that the catalogue is complete, that its metrics are empirically validated, or that a higher value is universally desirable. It defines a research programme and a structured methodology for investigating metric configurations and relationships among them in observations of digital identity representations. The next stage is not to produce a more comprehensive score, but to establish metric-specific operational protocols and evidence for the interpretations that each metric is intended to support.

---

## References

Brin, S., & Page, L. (1998). The anatomy of a large-scale hypertextual Web search engine. *Computer Networks and ISDN Systems, 30*(1–7), 107–117. https://doi.org/10.1016/S0169-7552(98)00110-X

Kane, M. T. (2001). Current concerns in validity theory. *Journal of Educational Measurement, 38*(4), 319–342. https://doi.org/10.1111/j.1745-3984.2001.tb01130.x

Köpcke, H., Thor, A., & Rahm, E. (2010). Evaluation of entity resolution approaches on real-world match problems. *Proceedings of the VLDB Endowment, 3*(1–2), 484–493. https://doi.org/10.14778/1920841.1920904

Messick, S. (1995). Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning. *American Psychologist, 50*(9), 741–749. https://doi.org/10.1037/0003-066X.50.9.741

Page, L., Brin, S., Motwani, R., & Winograd, T. (1999). *The PageRank citation ranking: Bringing order to the Web*. Stanford InfoLab Technical Report. https://ilpubs.stanford.edu:8090/422/

Shannon, C. E. (1948). A mathematical theory of communication. *The Bell System Technical Journal, 27*(3), 379–423. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x

Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J. J., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, 160018. https://doi.org/10.1038/sdata.2016.18

Zhelezniak, V., Savkov, A., Shen, A., & Hammerla, N. (2019). Correlation coefficients and semantic textual similarity. In *Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies* (pp. 951–962). Association for Computational Linguistics. https://doi.org/10.18653/v1/N19-1100

Beránek, D. (2026). *DIO/ODI Reference Model* (Version 0.9.0). Zenodo. https://doi.org/10.5281/zenodo.24085589

---

## Appendix A. Canonical metric equation strings

The table reproduces the twelve canonical metric identifiers, names, and plain-text descriptions from the machine-readable metric specifications. Each displayed equation below reproduces the corresponding `equation.latex` value verbatim. Display equations are outside the table so that mathematical vertical bars in LCD and ERQ cannot be interpreted as Markdown column delimiters. A `null` entry means that the canonical specification defines no general-purpose equation. The presence of a candidate equation does not imply operationalization or empirical validation.

| ID | Metric | Canonical plain-text description |
|---|---|---|
| SCI | Semantic Coherence Index | Mean pairwise cosine similarity across n representation embeddings. |
| DE | Disambiguation Entropy | Shannon entropy of the candidate distribution, optionally normalized by log2(k) when k > 1. |
| GAS | Graph Authority Score | No single operational formula is fixed for GAS in this version. |
| IC | Invariance Coefficient | A possible bounded transformation of an explicitly defined output-distance aggregate; D_out is not operationally fixed. |
| LCD | Local Cluster Density | Mean pairwise within-cluster distance and undirected simple-graph density, reported separately. |
| PPR | Personalized PageRank Reachability | Personalized PageRank stationary distribution with restart distribution v and damping parameter alpha. |
| NMC | Neighborhood Message Coherence | Cosine similarity between a canonical entity embedding and a declared aggregation of weighted neighborhood embeddings. |
| ERQ | Entity Retrieval Quality | Hit@k and Mean Reciprocal Rank over a declared query set. |
| CLC | Cross-Layer Consistency | Candidate weighted aggregate over corresponding assertion pairs; correspondence and consistency rules remain to be specified. |
| ABI | Attention Binding Indicator | No general-purpose operational equation is defined for ABI in this version. |
| NME | Neighborhood Message Entropy | Shannon entropy over a declared distribution of neighbor or relation categories. |
| LCov | Layer Coverage | Weighted coverage of a declared reference set, scoped to a research design. |

### Canonical equations

**SCI:**

\[
SCI=\frac{2}{n(n-1)}\sum_{i<j}\operatorname{cosim}(z_i,z_j)
\]

**DE:**

\[
H(X)=-\sum_{i=1}^{k}p(x_i)\log_2p(x_i),\quad DE_{\mathrm{norm}}=\frac{H(X)}{\log_2 k}
\]

**GAS:** `null` — No single operational formula is fixed for GAS in this version.

**IC:**

\[
IC=\frac{1}{1+D_{\mathrm{out}}}
\]

**LCD:**

\[
D_{\mathrm{geo}}(C)=\frac{2}{m(m-1)}\sum_{i<j}d(z_i,z_j),\quad \rho(C)=\frac{2|E_C|}{m(m-1)}
\]

**PPR:**

\[
r=\alpha P^{\mathsf T}r+(1-\alpha)v
\]

**NMC:**

\[
NMC=\operatorname{cosim}\left(z_e,\operatorname{Agg}\{w_jz_j:j\in N(e)\}\right)
\]

**ERQ:**

\[
\operatorname{Hit@k}(q)=\mathbb{1}[\operatorname{rank}_q\leq k],\quad \operatorname{MRR}=\frac{1}{|Q|}\sum_{q\in Q}\frac{1}{\operatorname{rank}_q}
\]

**CLC:**

\[
CLC=\frac{\sum_{(i,j)\in A}w_{ij}I(c_{ij})}{\sum_{(i,j)\in A}w_{ij}}
\]

**ABI:** `null` — No general-purpose operational equation is defined for ABI in this version.

**NME:**

\[
NME=-\sum_{i=1}^{k}p(c_i)\log_2p(c_i)
\]

**LCov:**

\[
LCov=\frac{\sum_{i=1}^{n}w_iI_i}{\sum_{i=1}^{n}w_i}
\]

## Version and reproducibility note

This full-text manuscript is publication version 0.1.1, editorial revision 1, prepared as a successor to the published DIO-MF 0.1.0 preprint. The revision preserves the methodological scope, metric specifications, mathematical expressions, and synthetic CMPA demonstration of version 0.1.0. It adds a standardized author affiliation and contact line, restores the complete approved DIO-MF keyword profile, and provides an explicit methodological disclosure of AI use. These are transparency, bibliographic, and metadata corrections; they do not add empirical validation or change the maturity status of the twelve metric specifications. The appendix continues to reproduce the canonical metric identifiers, statuses, and formula strings from the repository's machine-readable specifications. The synthetic demonstration remains illustrative and does not provide empirical validation of the metrics, probability calibration, inter-analyst reliability, predictive validity, causal effect, or CMPA superiority over expert inspection.

## Methodological Note on AI Use

The development of DIO-MF was human-led and model-assisted. AI systems were used iteratively as support instruments across the research and production process, not as autonomous authors or independent validators. Their contributions included exploratory dialogue and conceptual probing; adversarial examination of definitions, assumptions, and interpretation boundaries; support in structuring, drafting, and revising the methodological argument; assistance with mathematical and computational formalization; iteration over synthetic examples, test cases, and reproducibility checks; source discovery and preliminary synthesis; and editorial review.

The principal AI systems used in the development of DIO-MF were Gemini and GPT-based systems (including ChatGPT). Their roles varied by task and stage; neither was responsible for the complete manuscript or treated as an authoritative source. Other large language models were used at different points in the broader DIO/ODI research and development programme, but they did not play an equivalent primary role in the development of this methodology. This disclosure is scoped to DIO-MF and does not attempt to inventory every system used across the wider programme. Exact model-version identifiers are not enumerated because the work spans an extended period of changing systems and contemporaneous version-level records are incomplete.

AI-generated suggestions, summaries, candidate definitions, formulas, references, and code were treated as provisional material. The author selected, rejected, rewrote, and integrated suggestions. Sources and bibliographic details retained in the paper were checked against the cited source records where applicable. Mathematical expressions and metric definitions were checked against the repository's canonical specifications; generated examples and code were reviewed and tested as part of the reproducibility work. The synthetic CMPA fixtures are illustrative, author-reviewed test cases. They are not empirical observations produced by an AI system and do not constitute validation data.

The research questions, scope, conceptual framing, methodological commitments, metric selection, evidentiary requirements, interpretation boundaries, and final conclusions were determined by the author. AI assistance did not constitute independent peer review, empirical validation, or evidence that any metric in the provisional catalogue is operational or validated. The author retains sole responsibility for the manuscript's claims, source selection, interpretations, references, and final wording, and for any errors that remain.
