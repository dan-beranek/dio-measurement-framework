# Mathematical and Computational Methods Catalogue

**Version:** 0.1.0  
**Status:** Initial method inventory

This catalogue lists methods that may be used to calculate or analyze DIO-MF metrics. Methods are not themselves DIO-MF metrics. A method may support several metrics, and one metric may require several methods.

| Method | General role | Potential DIO-MF use |
|---|---|---|
| Cosine similarity | Compare vector orientation | SCI, NMC, and potentially CLC or other semantic comparisons |
| Euclidean distance | Measure geometric distance in a vector space | Embedding-space compactness, IC operationalizations, cluster analysis |
| Shannon entropy | Describe uncertainty or diversity in a distribution | DE, NME |
| Eigenvector centrality | Estimate graph-node importance from connected nodes | GAS |
| Personalized PageRank | Estimate graph reachability from a personalized seed distribution | PPR |
| Graph neural network message passing | Aggregate information across graph neighborhoods | GAS or neighborhood representation methods |
| Graph density | Describe the proportion of present edges relative to possible edges | Topological component of LCD |
| Nearest-neighbor search / HNSW | Retrieve approximate nearest vectors | Candidate generation and retrieval pipelines supporting ERQ |
| Clustering | Group observations by a declared similarity or distance procedure | CMPA, LCD, comparative profiles |
| Statistical association | Quantify relationships among variables or metric outputs | CMPA |
| Attention-weight extraction | Inspect model-internal attention distributions | Experimental ABI work |
| Sensitivity analysis | Examine output changes under controlled input perturbations | IC and robustness research |

## Method specification requirements

Where a method materially affects a result, record:

- method name and implementation/version;
- input representation and preprocessing;
- parameters and parameter-selection rationale;
- distance, similarity, or graph conventions;
- random seed and determinism settings where relevant;
- output precision and transformation;
- known implementation constraints.

## Method versus metric

A **metric** defines the phenomenon to be observed and the interpretation of its result. A **method** is a mathematical or computational procedure used within that measurement.

For example, cosine similarity is a calculation procedure. SCI is a candidate metric that applies a pairwise cosine-similarity procedure to a declared set of representation embeddings and preserves the resulting pairwise matrix as well as an aggregate description.

This distinction prevents the method catalogue from being mistaken for an expanded metric catalogue.
