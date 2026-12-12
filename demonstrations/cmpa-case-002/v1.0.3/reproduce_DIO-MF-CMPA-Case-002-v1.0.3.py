#!/usr/bin/env python3
"""Reproduce DIO-MF CMPA synthetic case v1.0.3.

Usage:
  python reproduce_DIO-MF-CMPA-Case-002-v1.0.3.py
  python reproduce_DIO-MF-CMPA-Case-002-v1.0.3.py --write-expected  # maintainer-only golden-file update

Standard library only. The default run reproduces metrics and complete structured
diagnostic records, then compares every diagnostic field (including evidence_refs)
with the shipped expected-output file. All input data are synthetic.
"""
from __future__ import annotations
import argparse, json, math, sys, hashlib
from pathlib import Path
from datetime import date

VERSION = "1.0.3"
HERE = Path(__file__).resolve().parent

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

def sha(obj):
    return hashlib.sha256(canonical(obj).encode("utf-8")).hexdigest()

def cosine(a,b):
    na=math.sqrt(sum(x*x for x in a)); nb=math.sqrt(sum(x*x for x in b))
    if na == 0 or nb == 0: raise ValueError("SCI is undefined for zero vectors.")
    if len(a) != len(b): raise ValueError("Embedding dimensions differ.")
    return sum(x*y for x,y in zip(a,b))/(na*nb)

def sci(reps):
    if len(reps) < 2: return None, []
    matrix=[[cosine(x["embedding"],y["embedding"]) for y in reps] for x in reps]
    values=[matrix[i][j] for i in range(len(reps)) for j in range(i+1,len(reps))]
    return sum(values)/len(values), matrix

def normalized_entropy(probabilities):
    if not probabilities: return None
    if len(probabilities)==1: return None
    if any(p < 0 for p in probabilities) or not math.isclose(sum(probabilities),1.0,abs_tol=1e-12):
        raise ValueError("Candidate probabilities must be non-negative and sum to one.")
    h=-sum(p*math.log2(p) for p in probabilities if p>0)
    return h/math.log2(len(probabilities))

def interval_nonoverlap(a,b):
    a0=date.fromisoformat(a["valid_from"]); b0=date.fromisoformat(b["valid_from"])
    a1=date.fromisoformat(a["valid_to"]) if a.get("valid_to") else date.max
    b1=date.fromisoformat(b["valid_to"]) if b.get("valid_to") else date.max
    return a1 < b0 or b1 < a0

def diagnose(case):
    evidence={e["evidence_id"]:e for e in case["evidence"]}
    assignments={a["assignment_hypothesis_id"]:a for a in case["assignment_hypotheses"]}
    reps={r["representation_id"]:r for r in case["representations"]}
    assertions={a["assertion_id"]:a for a in case["assertions"]}
    cluster=case["observation_context"]["resolver_cluster_id"]
    cluster_reps=[r for r in case["representations"] if r["resolver_cluster_id"]==cluster]
    cluster_member_ids={r["representation_id"] for r in cluster_reps}
    cluster_evidence=[e["evidence_id"] for e in case["evidence"] if e.get("type")=="observer_output" and cluster_member_ids.issubset(set(e.get("supports_representation_ids",[])))]

    # A referent is independently established only by a confirmed assignment
    # whose evidence item explicitly declares independence from the resolver.
    independent_confirmed=[]
    unresolved_assignments=[]
    for rep in cluster_reps:
        a=assignments[rep["assignment_hypothesis_id"]]
        if a["state"]=="confirmed":
            good=[]
            for ref in a["evidence_refs"]:
                ev=evidence.get(ref)
                if ev and ev.get("type")=="independent_identity_anchor" and ev.get("independence")=="independent_of_resolver" and a["assignment_hypothesis_id"] in ev.get("supports_assignment_hypotheses",[]):
                    good.append(ref)
            if good:
                independent_confirmed.append((a,good))
            else:
                unresolved_assignments.append(a["assignment_hypothesis_id"])
        else:
            unresolved_assignments.append(a["assignment_hypothesis_id"])
    established_refs={a["referent_hypothesis_id"] for a,_ in independent_confirmed}
    if len(established_refs)>=2:
        merge_status="supported"
        merge_interpretation="The resolver's single working cluster contains at least two referents independently established by evidence that is not produced by the resolver under test."
    elif unresolved_assignments:
        merge_status="unresolved"
        merge_interpretation="The cluster may contain a second referent, but the available independent evidence does not establish that distinction. Do not classify a referent merge as confirmed."
    else:
        merge_status="not_demonstrated"
        merge_interpretation="The available assignments do not establish multiple distinct referents in this resolver cluster."
    merge_refs=sorted(set(cluster_evidence+[ref for _,refs in independent_confirmed for ref in refs]))
    merge_record={
        "diagnosis_id":"CMPA-DIAG-REFERENT-MERGE",
        "status":merge_status,
        "interpretation":merge_interpretation,
        "resolver_cluster_id":cluster,
        "cluster_representation_ids":[r["representation_id"] for r in cluster_reps],
        "independently_established_referent_hypothesis_ids":sorted(established_refs),
        "unresolved_assignment_hypothesis_ids":sorted(set(unresolved_assignments)),
        "evidence_refs":merge_refs,
        "rule_id":"CMPA-RULE-01-CONFIRMED-DISTINCT-REFERENTS",
        "non_inference":"A resolver cluster label, semantic similarity, or a disputed assignment does not independently establish a merge. In this synthetic fixture, REF-A and REF-B are stipulated to denote different fictional people and are independently anchored in the positive state; in real data, unequal referent IDs alone do not establish distinct real-world persons."
    }

    # Source lineage: require explicit derivation-edge evidence for each derivative.
    lineage_records=[]
    for lineage in case["source_lineages"]:
        edges=lineage["derivation_edges"]
        valid_edges=[]
        for edge in edges:
            ev=evidence.get(edge["evidence_ref"])
            if ev and ev.get("type")=="source_lineage_evidence" and set(ev.get("supports_source_ids",[]))=={edge["derived_source_id"],edge["source_source_id"]}:
                valid_edges.append(edge)
        member_reps=[r["representation_id"] for r in case["representations"] if r["source_lineage_id"]==lineage["source_lineage_id"]]
        if len(member_reps)>1 and valid_edges:
            status="detected"
            interpretation="Multiple observed representations descend from one declared source lineage; they must not be counted as independent source confirmations."
        else:
            status="not_established"
            interpretation="The available provenance edges do not establish a repeated source lineage."
        lineage_records.append({
            "diagnosis_id":"CMPA-DIAG-SOURCE-LINEAGE-"+lineage["source_lineage_id"],
            "status":status,
            "interpretation":interpretation,
            "source_lineage_id":lineage["source_lineage_id"],
            "representation_ids":member_reps,
            "source_ids":lineage["member_source_ids"],
            "evidence_refs":[e["evidence_ref"] for e in valid_edges],
            "rule_id":"CMPA-RULE-02-EXPLICIT-DERIVATION-EDGES",
            "non_inference":"Different URLs or source IDs do not establish independence when derivation evidence links them; shared lineage does not by itself make a claim false."
        })

    # Temporal change: first reduce adjudicated cross-layer assertion pairs to
    # one canonical proposition each. This prevents a structural/narrative pair
    # from being counted as four independent temporal comparisons.
    temporal=[]
    by_ref_pred={}
    for pair in case["assertion_correspondences"]:
        left=assertions[pair["left_assertion_id"]]; right=assertions[pair["right_assertion_id"]]
        if pair["annotation_state"]!="adjudicated": continue
        if left["assignment_hypothesis_id"]!=right["assignment_hypothesis_id"]: continue
        if left["representation_id"]!=right["representation_id"]: continue
        if left["layer"]==right["layer"] or left["predicate_id"]!=right["predicate_id"]: continue
        if left["value"]!=right["value"] or left["valid_from"]!=right["valid_from"] or left.get("valid_to")!=right.get("valid_to"): continue
        assignment=assignments[left["assignment_hypothesis_id"]]
        if assignment["state"]!="confirmed": continue
        canonical_assertion=left if left["layer"]=="structural" else right
        pair_evidence=sorted(set(pair["evidence_refs"]+left["evidence_refs"]+right["evidence_refs"]+assignment["evidence_refs"]))
        by_ref_pred.setdefault((assignment["referent_hypothesis_id"],canonical_assertion["predicate_id"]),[]).append((canonical_assertion,assignment,pair["correspondence_id"],pair_evidence))
    for (ref,pred),items in by_ref_pred.items():
        for i in range(len(items)):
            for j in range(i+1,len(items)):
                left,la,left_pair,left_ev=items[i]; right,ra,right_pair,right_ev=items[j]
                if left["value"]!=right["value"] and interval_nonoverlap(left,right):
                    temporal.append({"referent_hypothesis_id":ref,"predicate_id":pred,"left_assertion_id":left["assertion_id"],"right_assertion_id":right["assertion_id"],"left_correspondence_id":left_pair,"right_correspondence_id":right_pair,"left_assignment_hypothesis_id":la["assignment_hypothesis_id"],"right_assignment_hypothesis_id":ra["assignment_hypothesis_id"],"left_valid_interval":{"from":left["valid_from"],"to":left.get("valid_to")},"right_valid_interval":{"from":right["valid_from"],"to":right.get("valid_to")},"evidence_refs":sorted(set(left_ev+right_ev))})
    temporal_record={
        "diagnosis_id":"CMPA-DIAG-TEMPORAL-CHANGE-REF-A",
        "status":"supported" if temporal else "not_demonstrated",
        "interpretation":"The two affiliation assertions concern the same independently assigned referent and have different values in non-overlapping valid-time intervals; this supports a temporal change, not a simultaneous contradiction." if temporal else "No sufficiently supported, non-overlapping change was found.",
        "matched_assertion_pairs":temporal,
        "evidence_refs":sorted(set(ref for p in temporal for ref in p["evidence_refs"])),
        "rule_id":"CMPA-RULE-03-SAME-REFERENT-NONOVERLAPPING-VALID-TIME",
        "non_inference":"A temporal change is not Temporal Discontinuity unless a downstream reconstruction fails to preserve continuity across the legitimate transformation."
    }

    # Cross-layer correspondences: both assertions need explicit different layers,
    # same assignment hypothesis, same predicate, and adjudicated correspondence.
    clc=[]
    for pair in case["assertion_correspondences"]:
        left=assertions[pair["left_assertion_id"]]; right=assertions[pair["right_assertion_id"]]
        assignment=assignments[left["assignment_hypothesis_id"]]
        reasons=[]
        if left["assignment_hypothesis_id"]!=right["assignment_hypothesis_id"]: reasons.append("different_assignment_hypotheses")
        if left["representation_id"]!=right["representation_id"]: reasons.append("different_representations")
        if left["layer"]==right["layer"]: reasons.append("not_cross_layer")
        if left["predicate_id"]!=right["predicate_id"]: reasons.append("different_predicates")
        if left["valid_from"]!=right["valid_from"] or left.get("valid_to")!=right.get("valid_to"): reasons.append("different_valid_time_intervals")
        if pair["annotation_state"]!="adjudicated": reasons.append("correspondence_not_adjudicated")
        evrefs=pair["evidence_refs"]+left["evidence_refs"]+right["evidence_refs"]+assignment["evidence_refs"]
        if assignment["state"]!="confirmed" or reasons:
            status="unresolved"
            interpretation="A cross-layer pair is recorded, but its referent assignment or correspondence conditions are not sufficiently established."
        else:
            status="consistent" if left["value"]==right["value"] else "conflicting"
            interpretation="The paired structural and narrative assertions agree on the normalized value." if status=="consistent" else "The paired structural and narrative assertions differ; this is a candidate cross-layer conflict requiring scope and source review."
        clc.append({
            "diagnosis_id":"CMPA-DIAG-CLC-"+pair["correspondence_id"],
            "status":status,
            "interpretation":interpretation,
            "correspondence_id":pair["correspondence_id"],
            "assertion_ids":[left["assertion_id"],right["assertion_id"]],
            "layers":[left["layer"],right["layer"]],
            "assignment_hypothesis_id":assignment["assignment_hypothesis_id"],
            "referent_hypothesis_id":assignment["referent_hypothesis_id"],
            "predicate_id":left["predicate_id"],
            "values":[left["value"],right["value"]],
            "valid_intervals":[{"from":left["valid_from"],"to":left.get("valid_to")},{"from":right["valid_from"],"to":right.get("valid_to")}],
            "unresolved_reasons":reasons+(["assignment_state_"+assignment["state"]] if assignment["state"]!="confirmed" else []),
            "evidence_refs":sorted(set(evrefs)),
            "rule_id":"CMPA-RULE-04-ADJUDICATED-CROSS-LAYER-PAIR",
            "non_inference":"Agreement across two representations of an assertion does not establish factual truth; an unresolved referent assignment prevents an identity-level CLC conclusion."
        })

    # Metric values: same for both test scenarios by construction.
    all_sci, matrix=sci(case["representations"])
    by_lineage={}
    for rep in case["representations"]: by_lineage.setdefault(rep["source_lineage_id"],rep)
    collapsed=list(by_lineage.values())
    dedup_sci,_=sci(collapsed)
    only_a=[r for r in collapsed if assignments[r["assignment_hypothesis_id"]]["referent_hypothesis_id"]=="REF-A"]
    # If only A lineage remains, compare old A and current A.
    a_sci,_=sci(only_a)
    query=case["queries"][0]
    if query["judgement_status"]!="complete":
        raise ValueError("This fixture's MRR calculation requires a complete, predeclared relevance-judgement set.")
    unjudged=set(query["ranked_result_representation_ids"])-set(query["relevance_judgements"])
    if unjudged:
        raise ValueError(f"Ranked representations lack relevance judgements: {sorted(unjudged)}")
    de=normalized_entropy(list(query["candidate_probabilities"].values()))
    ranks=[rid for rid in query["ranked_result_representation_ids"] if query["relevance_judgements"].get(rid)==1]
    rr=1.0/(query["ranked_result_representation_ids"].index(ranks[0])+1) if ranks else 0.0
    hit1=int(any(query["relevance_judgements"].get(rid)==1 for rid in query["ranked_result_representation_ids"][:1]))
    hit2=int(any(query["relevance_judgements"].get(rid)==1 for rid in query["ranked_result_representation_ids"][:2]))
    metric_results={
        "SCI_all_five":round(all_sci,10),
        "SCI_after_source_lineage_collapse":round(dedup_sci,10),
        "SCI_after_lineage_collapse_and_A_only":round(a_sci,10),
        "SCI_pairwise_matrix":{"representation_order":[r["representation_id"] for r in case["representations"]],"values":[[round(v,10) for v in row] for row in matrix]},
        "DE_normalized":round(de,10),
        "DE_candidate_probabilities":query["candidate_probabilities"],
        "ERQ":{"query_id":query["query_id"],"ranked_result_representation_ids":query["ranked_result_representation_ids"],"relevance_judgements":query["relevance_judgements"],"Hit@1":hit1,"Hit@2":hit2,"MRR":round(rr,10),"denominator":1,"judgement_status":query["judgement_status"]}
    }
    first_relevant_id=ranks[0] if ranks else None
    first_relevant_rank=query["ranked_result_representation_ids"].index(first_relevant_id)+1 if first_relevant_id else None
    query_evidence=list(query["judgement_basis_evidence_refs"])
    for rid in query["ranked_result_representation_ids"]:
        for assertion in case["assertions"]:
            if assertion["representation_id"]==rid:
                query_evidence.extend(assertion["evidence_refs"])
    erq_record={
        "diagnosis_id":"CMPA-DIAG-ERQ-QUERY-SOUTH-CURRENT",
        "status":"rank_miss_at_1" if hit1==0 and first_relevant_rank else "no_relevant_result" if not first_relevant_id else "hit_at_1",
        "interpretation":"The first-ranked representation does not satisfy the predeclared current South University criterion; the first relevant representation occurs at rank 2. This is a query-specific retrieval miss at rank 1.",
        "query_id":query["query_id"],
        "ranked_result_representation_ids":query["ranked_result_representation_ids"],
        "first_relevant_representation_id":first_relevant_id,
        "first_relevant_rank":first_relevant_rank,
        "metric_values":{"Hit@1":hit1,"Hit@2":hit2,"MRR":round(rr,10),"judged_query_denominator":1},
        "evidence_refs":sorted(set(query_evidence)),
        "rule_id":"CMPA-RULE-05-PREDECLARED-REPRESENTATION-RELEVANCE",
        "non_inference":"This query-specific retrieval miss does not establish that the top result is a different real-world referent; it does not establish Merge Failure or Entity Substitution without independent referent evidence and the resulting reconstruction."
    }

    # DE identifies the system-preferred candidate by its highest probability.
    # The diagnostic then evaluates that candidate's explicitly declared
    # candidate-side representation mapping and the mapped representation's
    # predeclared ERQ relevance judgement. DE entropy is descriptive only; it
    # is not a decision threshold or a relevance signal.
    ranked_positions={rid:i+1 for i,rid in enumerate(query["ranked_result_representation_ids"])}
    candidate_links=[]
    for assignment_id, probability in sorted(query["candidate_probabilities"].items(), key=lambda item:(-item[1],item[0])):
        assignment=assignments[assignment_id]
        # Do not infer this forward mapping from the reverse pointer on a
        # representation or from shared query_id. The candidate hypothesis
        # must itself declare representation_id.
        representation_id=assignment.get("representation_id")
        if not representation_id:
            candidate_links.append({
                "assignment_hypothesis_id":assignment_id,
                "assignment_state":assignment["state"],
                "referent_hypothesis_id":assignment["referent_hypothesis_id"],
                "candidate_probability":probability,
                "mapping_status":"missing",
                "representation_id":None,
                "erq_rank":None,
                "erq_relevance_judgement":None
            })
            continue
        representation=reps.get(representation_id)
        if representation is None:
            candidate_links.append({
                "assignment_hypothesis_id":assignment_id,
                "assignment_state":assignment["state"],
                "referent_hypothesis_id":assignment["referent_hypothesis_id"],
                "candidate_probability":probability,
                "mapping_status":"target_representation_not_found",
                "representation_id":representation_id,
                "erq_rank":None,
                "erq_relevance_judgement":None
            })
            continue
        if representation.get("assignment_hypothesis_id") != assignment_id:
            raise ValueError(f"DE–ERQ mapping mismatch for {assignment_id}: representation's reverse assignment link differs.")
        rank=ranked_positions.get(representation_id)
        judgement=query["relevance_judgements"].get(representation_id) if rank is not None else None
        candidate_links.append({
            "assignment_hypothesis_id":assignment_id,
            "assignment_state":assignment["state"],
            "referent_hypothesis_id":assignment["referent_hypothesis_id"],
            "candidate_probability":probability,
            "mapping_status":"mapped",
            "representation_id":representation_id,
            "erq_rank":rank,
            "erq_relevance_judgement":judgement
        })

    dominant=candidate_links[0] if candidate_links else None
    sorted_probs=sorted(query["candidate_probabilities"].values(), reverse=True)
    top_probability=sorted_probs[0] if sorted_probs else None
    unique_top_candidate=bool(sorted_probs) and (len(sorted_probs)==1 or sorted_probs[0] > sorted_probs[1])
    top_mapping_present=bool(dominant and dominant["mapping_status"]=="mapped")
    top_mapping_ranked=bool(top_mapping_present and dominant["erq_rank"] is not None)
    top_relevance=dominant.get("erq_relevance_judgement") if dominant else None
    unresolved_reasons=[]
    if not unique_top_candidate:
        unresolved_reasons.append("DE_does_not_identify_a_unique_top_candidate")
    if not top_mapping_present:
        unresolved_reasons.append("top_candidate_has_no_declared_candidate_to_representation_mapping")
    elif not top_mapping_ranked:
        unresolved_reasons.append("mapped_representation_is_not_in_the_ERQ_ranked_results")
    elif top_relevance not in (0,1):
        unresolved_reasons.append("top_candidate_representation_has_no_adjudicated_ERQ_relevance_judgement")

    if unresolved_reasons:
        top_candidate_status="unresolved"
    elif top_relevance==0:
        top_candidate_status="supported"
    else:
        top_candidate_status="not_demonstrated"

    # Lower-probability relevant candidates are reported as context only; they
    # do not change the decision basis for this rule.
    lower_probability_relevant=[x for x in candidate_links[1:] if x["mapping_status"]=="mapped" and x["erq_relevance_judgement"]==1]
    query_evidence=list(query["judgement_basis_evidence_refs"])
    for rid in query["ranked_result_representation_ids"]:
        for assertion in case["assertions"]:
            if assertion["representation_id"]==rid:
                query_evidence.extend(assertion["evidence_refs"])
    cross_metric_evidence=list(query["candidate_distribution_evidence_refs"])+query_evidence
    for link in candidate_links:
        if link["mapping_status"]=="mapped":
            cross_metric_evidence.extend(assignments[link["assignment_hypothesis_id"]]["evidence_refs"])
    cross_metric_record={
        "diagnosis_id":"CMPA-DIAG-DE-ERQ-TOP-CANDIDATE-RELEVANCE-MISMATCH",
        "status":top_candidate_status,
        "interpretation":(
            "The highest-probability DE candidate is explicitly mapped to an ERQ-ranked representation, and the predeclared relevance judgement marks that representation as irrelevant to the query. The DE candidate preference and ERQ rank order do not contradict one another; the mismatch is between the system-preferred candidate and the judged query relevance. DE entropy describes the candidate distribution and does not determine this diagnosis."
            if top_candidate_status=="supported" else
            "The top-candidate relevance mismatch is unresolved because the required unique-candidate, explicit candidate-to-representation mapping, ranked-result, or adjudicated relevance link is unavailable. DE entropy and the metric scores remain descriptive and cannot substitute for the missing link."
            if top_candidate_status=="unresolved" else
            "The highest-probability DE candidate is explicitly mapped to an ERQ-ranked representation that is judged relevant to the predeclared query; this rule therefore does not identify a top-candidate relevance mismatch."
        ),
        "metric_ids":["DE","ERQ"],
        "query_id":query["query_id"],
        "decision_basis":["unique_highest_probability_candidate","explicit_assignment_hypothesis_to_representation_mapping","representation_present_in_ERQ_ranked_results","adjudicated_ERQ_relevance_judgement"],
        "DE":{
            "normalized_entropy":round(de,10),
            "maximum_candidate_probability":dominant["candidate_probability"] if dominant else None,
            "second_highest_candidate_probability":sorted_probs[1] if len(sorted_probs)>1 else None,
            "dominance_margin":round(sorted_probs[0]-sorted_probs[1],10) if len(sorted_probs)>1 else None,
            "candidate_probabilities":query["candidate_probabilities"],
            "entropy_role":"descriptive_only; not a decision criterion for this rule"
        },
        "candidate_to_representation_links":candidate_links,
        "dominant_candidate_assignment_hypothesis_id":dominant["assignment_hypothesis_id"] if dominant else None,
        "dominant_candidate_representation_id":dominant.get("representation_id") if dominant else None,
        "dominant_candidate_erq_rank":dominant.get("erq_rank") if dominant else None,
        "dominant_candidate_relevance_judgement":top_relevance,
        "erq_top_ranked_representation_id":query["ranked_result_representation_ids"][0] if query["ranked_result_representation_ids"] else None,
        "lower_probability_relevant_links":[{
            "assignment_hypothesis_id":x["assignment_hypothesis_id"],
            "representation_id":x["representation_id"],
            "candidate_probability":x["candidate_probability"],
            "erq_rank":x["erq_rank"]
        } for x in lower_probability_relevant],
        "unresolved_reasons":unresolved_reasons,
        "evidence_refs":sorted(set(cross_metric_evidence)),
        "rule_id":"CMPA-RULE-06-TOP-CANDIDATE-RELEVANCE-MISMATCH",
        "non_inference":"This rule evaluates the explicit candidate-hypothesis-to-representation mapping and the mapped representation's query-specific ERQ relevance judgement. The DE probability distribution identifies the system-preferred candidate; its entropy only describes distribution shape and does not decide relevance. Rank is reported as context, not as a second ranking that must agree or disagree with DE. The output does not establish probability calibration, real-world identity, causation, or a DIO/ODI failure mode."
    }

    # Fair comparison: each mode has the same source-fact digest. Only reporting
    # and application of typed joins differs; CMPA receives no additional facts.
    facts={k:case[k] for k in ["evidence","assignment_hypotheses","representations","assertions","assertion_correspondences","source_lineages","queries"]}
    facts_digest=sha(facts)
    mode_digests={"aggregate_only":facts_digest,"ordinary_disaggregated":facts_digest,"cmpa_linked":facts_digest}
    comparison={
        "same_input_facts_digest":facts_digest,
        "per_mode_input_facts_sha256":mode_digests,
        "same_facts_in_all_modes":len(set(mode_digests.values()))==1,
        "aggregate_only":{"input_facts_digest":mode_digests["aggregate_only"],"displayed":"aggregate metric values only","join_execution":"none","diagnosis":"not_reconstructable_from_aggregate_values_alone"},
        "ordinary_disaggregated":{"input_facts_digest":mode_digests["ordinary_disaggregated"],"displayed":"the complete same evidence records, metrics, assignment states, timestamps, lineage edges, cross-layer annotations, and query judgements","join_execution":"no common CMPA join rules applied; human inspection may reconstruct the diagnosis","diagnosis":"available_to_expert_inspection_but_not_emitted_as_a_standardized_linked_record"},
        "cmpa_linked":{"input_facts_digest":mode_digests["cmpa_linked"],"displayed":"the complete same evidence records plus deterministic typed joins and rule dispositions","join_execution":"CMPA-RULE-01 through CMPA-RULE-06","diagnosis":"structured_records_with_evidence_refs_including_a_DE_ERQ_cross_metric_diagnostic"}
    }
    diagnostic_records=[merge_record,*lineage_records,temporal_record,*clc,erq_record,cross_metric_record]
    known_evidence_ids=set(evidence)
    for record in diagnostic_records:
        missing=set(record.get("evidence_refs",[]))-known_evidence_ids
        if missing: raise ValueError(f"Diagnostic {record.get('diagnosis_id')} references missing evidence: {sorted(missing)}")
    for assertion in case["assertions"]:
        assignment=assignments[assertion["assignment_hypothesis_id"]]
        if assertion["referent_hypothesis_id"]!=assignment["referent_hypothesis_id"]:
            raise ValueError(f"Assertion {assertion['assertion_id']} has a referent label inconsistent with its assignment hypothesis.")
    if not comparison["same_facts_in_all_modes"]:
        raise ValueError("Reporting modes do not share the same source-fact digest.")
    return {
        "fixture_id":case["fixture_id"],"protocol_version":VERSION,"case_type":case["case_type"],
        "input_facts_sha256":facts_digest,"metric_outputs":metric_results,
        "reporting_comparison":comparison,
        "diagnostic_records":diagnostic_records,
        "diagnostic_summary":{
            "referent_merge":merge_status,
            "source_lineage":lineage_records[0]["status"] if lineage_records else "not_established",
            "temporal_change":temporal_record["status"],
            "erq_query_result":erq_record["status"],
            "top_candidate_relevance_mismatch":cross_metric_record["status"],
            "cross_layer_pairs":{x["correspondence_id"]:x["status"] for x in clc},
        }
    }

def validate_paired_evidence_states(pos_case, neg_case):
    """Validate the declared positive/negative fixture state delta.

    This is a paired-state comparison, not a causal ablation that infers
    adjudication automatically from the deletion of one evidence item.
    """
    allowed_top_level={"fixture_id","case_type","notice","evidence","assignment_hypotheses","assertions"}
    if set(pos_case)!=set(neg_case):
        raise AssertionError("Positive and negative fixtures have different top-level fields.")
    for key in set(pos_case)-allowed_top_level:
        if pos_case[key]!=neg_case[key]:
            raise AssertionError(f"Unexpected paired-state change outside declared fields: {key}")
    if pos_case["case_type"]!="synthetic_demonstration" or neg_case["case_type"]!="synthetic_negative_test":
        raise AssertionError("Unexpected positive/negative case_type values.")

    pos_evidence={e["evidence_id"]:e for e in pos_case["evidence"]}
    neg_evidence={e["evidence_id"]:e for e in neg_case["evidence"]}
    if set(pos_evidence)-set(neg_evidence)!={"EV-B-INDEPENDENT-ANCHOR"} or set(neg_evidence)-set(pos_evidence):
        raise AssertionError("The paired evidence states must differ by exactly the declared B anchor removal.")
    for evidence_id in set(pos_evidence)&set(neg_evidence):
        if pos_evidence[evidence_id]!=neg_evidence[evidence_id]:
            raise AssertionError(f"Unexpected change in shared evidence record: {evidence_id}")

    pos_assignments={a["assignment_hypothesis_id"]:a for a in pos_case["assignment_hypotheses"]}
    neg_assignments={a["assignment_hypothesis_id"]:a for a in neg_case["assignment_hypotheses"]}
    if set(pos_assignments)!=set(neg_assignments):
        raise AssertionError("Positive and negative fixtures have different assignment hypothesis sets.")
    allowed_assignment_fields={"state","referent_hypothesis_id","evidence_refs","adjudication_basis"}
    for assignment_id in pos_assignments:
        pa,na=pos_assignments[assignment_id],neg_assignments[assignment_id]
        if assignment_id!="ASG-B-CURRENT":
            if pa!=na: raise AssertionError(f"Unexpected assignment change: {assignment_id}")
        else:
            if pa["state"]!="confirmed" or pa["referent_hypothesis_id"]!="REF-B" or pa["evidence_refs"]!=["EV-B-INDEPENDENT-ANCHOR"]:
                raise AssertionError("Positive B assignment is not the declared anchor-backed state.")
            if na["state"]!="disputed" or na["referent_hypothesis_id"]!="HYP-B-UNRESOLVED" or na["evidence_refs"]:
                raise AssertionError("Negative B assignment is not the declared unresolved state.")
            p_rest={k:v for k,v in pa.items() if k not in allowed_assignment_fields}
            n_rest={k:v for k,v in na.items() if k not in allowed_assignment_fields}
            if p_rest!=n_rest: raise AssertionError("Unexpected non-adjudication field change in ASG-B-CURRENT.")

    pos_assertions={a["assertion_id"]:a for a in pos_case["assertions"]}
    neg_assertions={a["assertion_id"]:a for a in neg_case["assertions"]}
    if set(pos_assertions)!=set(neg_assertions):
        raise AssertionError("Positive and negative fixtures have different assertion sets.")
    for assertion_id in pos_assertions:
        pa,na=pos_assertions[assertion_id],neg_assertions[assertion_id]
        if pa.get("assignment_hypothesis_id")=="ASG-B-CURRENT":
            if pa["referent_hypothesis_id"]!="REF-B" or na["referent_hypothesis_id"]!="HYP-B-UNRESOLVED":
                raise AssertionError(f"B assertion {assertion_id} does not carry the matching assignment-state hypothesis.")
            p_rest={k:v for k,v in pa.items() if k!="referent_hypothesis_id"}
            n_rest={k:v for k,v in na.items() if k!="referent_hypothesis_id"}
            if p_rest!=n_rest: raise AssertionError(f"Unexpected assertion-content change: {assertion_id}")
        elif pa!=na:
            raise AssertionError(f"Unexpected assertion change outside ASG-B-CURRENT: {assertion_id}")

def validate_unmapped_candidate_case(positive_case, unmapped_case):
    """Verify a one-edge mapping omission while all metric inputs stay fixed.

    The reverse assignment_hypothesis_id on REP-B is deliberately retained as
    a trap: RULE-06 must not infer the missing candidate->representation edge
    by reversing another relation.
    """
    allowed_top_level={"fixture_id","case_type","notice","assignment_hypotheses"}
    if set(positive_case)!=set(unmapped_case):
        raise AssertionError("Positive and unmapped fixtures have different top-level fields.")
    for key in set(positive_case)-allowed_top_level:
        if positive_case[key]!=unmapped_case[key]:
            raise AssertionError(f"Unmapped fixture changes unrelated top-level data: {key}")
    if unmapped_case["case_type"]!="synthetic_missing_mapping_regression":
        raise AssertionError("Unexpected missing-mapping case_type.")
    pos_assignments={x["assignment_hypothesis_id"]:x for x in positive_case["assignment_hypotheses"]}
    unmapped_assignments={x["assignment_hypothesis_id"]:x for x in unmapped_case["assignment_hypotheses"]}
    if set(pos_assignments)!=set(unmapped_assignments):
        raise AssertionError("Positive and unmapped fixtures have different assignment hypothesis IDs.")
    for assignment_id, original in pos_assignments.items():
        altered=unmapped_assignments[assignment_id]
        if assignment_id=="ASG-B-CURRENT":
            if "representation_id" not in original or "representation_id" in altered:
                raise AssertionError("The unmapped case must remove only ASG-B-CURRENT.representation_id.")
            original_rest={k:v for k,v in original.items() if k!="representation_id"}
            if original_rest!=altered:
                raise AssertionError("The unmapped candidate assignment changed fields other than representation_id.")
        elif original!=altered:
            raise AssertionError(f"Unexpected assignment change in unmapped case: {assignment_id}")
    # Keep the inverse pointer and all ERQ observations intact; RULE-06 must
    # not reconstruct the missing forward mapping from that inverse pointer.
    rep_b=next(r for r in unmapped_case["representations"] if r["representation_id"]=="REP-B-CURRENT")
    if rep_b.get("assignment_hypothesis_id")!="ASG-B-CURRENT":
        raise AssertionError("Regression fixture must retain REP-B's reverse assignment pointer.")
    pos_query=positive_case["queries"][0]
    unmapped_query=unmapped_case["queries"][0]
    for key in ("candidate_probabilities","ranked_result_representation_ids","relevance_judgements","judgement_status"):
        if pos_query[key]!=unmapped_query[key]:
            raise AssertionError(f"Unmapped fixture changed the metric input {key}.")


def validate_temporal_identity_separation(case):
    """Ensure assertion expiry does not terminate a representation assignment.

    Runs on positive, negative, and missing-mapping fixtures. The 2025-02-02
    recorded_at value is retrospective adjudication metadata, not information
    available to the 2025-02-01 retrieval system.
    """
    as_of = date.fromisoformat(case["observation_context"]["observation_as_of"])
    assignments = {x["assignment_hypothesis_id"]: x for x in case["assignment_hypotheses"]}
    representations = {x["representation_id"]: x for x in case["representations"]}

    # No A assignment receives assertion dates as its own temporal scope.
    a_assignment_ids = ("ASG-A-OLD", "ASG-A-COPY-1", "ASG-A-COPY-2", "ASG-A-CURRENT")
    for assignment_id in a_assignment_ids:
        assignment = assignments[assignment_id]
        if assignment["referent_hypothesis_id"] != "REF-A":
            raise AssertionError(f"{assignment_id} must retain the REF-A hypothesis.")
        if "valid_from" in assignment or "valid_to" in assignment:
            raise AssertionError(f"{assignment_id} must not inherit an assertion validity interval.")
        representation = representations[assignment["representation_id"]]
        if representation["assignment_hypothesis_id"] != assignment_id:
            raise AssertionError(f"{assignment_id} has no matching representation pointer.")
    for copy_id in ("ASG-A-COPY-1", "ASG-A-COPY-2"):
        copy_assignment = assignments[copy_id]
        if copy_assignment["state"] != "candidate":
            raise AssertionError(f"{copy_id} must remain a candidate assignment.")
        if not copy_assignment["adjudication_basis"].startswith("derived-from source lineage only"):
            raise AssertionError(f"{copy_id} has no independent mapping-specific temporal evidence.")
    if assignments["ASG-A-CURRENT"]["state"] != "confirmed":
        raise AssertionError("ASG-A-CURRENT must remain confirmed.")
    if assignments["ASG-A-OLD"]["state"] != "confirmed":
        raise AssertionError("ASG-A-OLD must remain confirmed.")
    b_assignment = assignments["ASG-B-CURRENT"]
    if "valid_from" in b_assignment or "valid_to" in b_assignment:
        raise AssertionError("ASG-B-CURRENT must not infer assignment time bounds from its identity anchor or affiliation assertion.")
    if b_assignment["state"] == "confirmed":
        if b_assignment["referent_hypothesis_id"] != "REF-B" or b_assignment["evidence_refs"] != ["EV-B-INDEPENDENT-ANCHOR"]:
            raise AssertionError("Confirmed B assignment must rely on the independent identity anchor.")
    elif b_assignment["state"] == "disputed":
        if b_assignment["evidence_refs"]:
            raise AssertionError("Disputed B assignment must not cite independent assignment evidence.")
    else:
        raise AssertionError("Unexpected ASG-B-CURRENT assignment state.")

    b_assertions = [
        x for x in case["assertions"]
        if x["assignment_hypothesis_id"] == "ASG-B-CURRENT"
        and x["predicate_id"] == "affiliation"
    ]
    if len(b_assertions) != 2 or any(
        x["value"] != "North Research Institute"
        or x.get("valid_from") != "2022-01-01"
        or x.get("valid_to") is not None
        for x in b_assertions
    ):
        raise AssertionError("B affiliation validity must remain on the two assertion records, not on the assignment.")
    old_assignment = assignments["ASG-A-OLD"]
    if old_assignment["state"] != "confirmed" or old_assignment["referent_hypothesis_id"] != "REF-A":
        raise AssertionError("The old representation must remain assigned to REF-A.")
    old_representation = representations["REP-A-OLD"]
    if old_representation["assignment_hypothesis_id"] != "ASG-A-OLD":
        raise AssertionError("REP-A-OLD must retain its explicit ASG-A-OLD mapping.")

    old_assertions = [
        x for x in case["assertions"]
        if x["assignment_hypothesis_id"] == "ASG-A-OLD"
    ]
    if len(old_assertions) != 2:
        raise AssertionError("Expected the two old-profile affiliation assertions.")
    for assertion in old_assertions:
        if assertion["referent_hypothesis_id"] != "REF-A":
            raise AssertionError("Old-profile assertion has an inconsistent referent hypothesis.")
        if assertion["value"] != "North Research Institute":
            raise AssertionError("Unexpected value in the old-profile affiliation assertion.")
        if not assertion.get("valid_from") or not assertion.get("valid_to"):
            raise AssertionError("The old affiliation assertion must retain its own validity interval.")
        assertion_end = date.fromisoformat(assertion["valid_to"])
        if assertion_end >= as_of:
            raise AssertionError("The old North affiliation must have expired by the query date.")

    query = case["queries"][0]
    as_of_text = as_of.isoformat()
    if as_of_text not in query["task"] or "South University" not in query["task"]:
        raise AssertionError("The query must ask for a current South University affiliation at the declared date.")
    if "REP-A-OLD" in query["ranked_result_representation_ids"]:
        raise AssertionError("The expired old-affiliation profile must not be used as a current-affiliation result.")

    current_representation = representations["REP-A-CURRENT"]
    current_assignment = assignments[current_representation["assignment_hypothesis_id"]]
    if current_assignment["referent_hypothesis_id"] != "REF-A" or current_assignment["state"] != "confirmed":
        raise AssertionError("The current A representation must also be independently assigned to REF-A.")
    current_assertions = [
        x for x in case["assertions"]
        if x["representation_id"] == "REP-A-CURRENT"
        and x["predicate_id"] == "affiliation"
        and x["value"] == "South University"
    ]
    if not current_assertions:
        raise AssertionError("No current South University assertion is attached to REP-A-CURRENT.")
    if not any(
        date.fromisoformat(x["valid_from"]) <= as_of
        and (not x.get("valid_to") or date.fromisoformat(x["valid_to"]) >= as_of)
        for x in current_assertions
    ):
        raise AssertionError("REP-A-CURRENT has no South University assertion valid at the query date.")
    if query["relevance_judgements"].get("REP-A-CURRENT") != 1:
        raise AssertionError("The current A representation must remain judged relevant to the query.")

    recorded_at_date = date.fromisoformat(old_assignment["recorded_at"][:10])
    if recorded_at_date <= as_of:
        raise AssertionError("Expected the independent assignment adjudication to be recorded after the query date.")
    return True


def main():
    parser=argparse.ArgumentParser(description="Reproduce and verify the DIO-MF CMPA synthetic demonstration.")
    parser.add_argument("--write-expected",action="store_true",help="rewrite the golden expected-output JSON after intentional protocol changes")
    args=parser.parse_args()
    positive_path=HERE/f"DIO-MF-CMPA-Case-002-positive-v{VERSION}.json"
    negative_path=HERE/f"DIO-MF-CMPA-Case-002-negative-v{VERSION}.json"
    unmapped_path=HERE/f"DIO-MF-CMPA-Case-002-unmapped-v{VERSION}.json"
    pos_case,neg_case,unmapped_case=[json.loads(path.read_text(encoding="utf-8")) for path in [positive_path,negative_path,unmapped_path]]
    pos,neg,unmapped=diagnose(pos_case),diagnose(neg_case),diagnose(unmapped_case)

    # The positive/negative pair compares two internally consistent evidence
    # states; the third fixture removes only the candidate-side mapping edge.
    validate_paired_evidence_states(pos_case,neg_case)
    validate_unmapped_candidate_case(pos_case,unmapped_case)
    temporal_identity_checks = {
        "positive": validate_temporal_identity_separation(pos_case),
        "negative": validate_temporal_identity_separation(neg_case),
        "unmapped": validate_temporal_identity_separation(unmapped_case),
    }

    assert pos["diagnostic_summary"]["referent_merge"]=="supported", pos["diagnostic_summary"]
    assert neg["diagnostic_summary"]["referent_merge"]=="unresolved", neg["diagnostic_summary"]
    assert pos["diagnostic_summary"]["source_lineage"]==neg["diagnostic_summary"]["source_lineage"]=="detected"
    assert pos["diagnostic_summary"]["temporal_change"]==neg["diagnostic_summary"]["temporal_change"]=="supported"
    assert pos["metric_outputs"]==neg["metric_outputs"], "Paired evidence states must hold metric outputs constant."
    assert pos["metric_outputs"]==unmapped["metric_outputs"], "Missing mapping must not change metric scores or ERQ order."
    pos_merge=next(x for x in pos["diagnostic_records"] if x["diagnosis_id"]=="CMPA-DIAG-REFERENT-MERGE")
    neg_merge=next(x for x in neg["diagnostic_records"] if x["diagnosis_id"]=="CMPA-DIAG-REFERENT-MERGE")
    assert pos_merge["resolver_cluster_id"]==neg_merge["resolver_cluster_id"] and pos_merge["cluster_representation_ids"]==neg_merge["cluster_representation_ids"]
    assert pos["diagnostic_summary"]["erq_query_result"]==neg["diagnostic_summary"]["erq_query_result"]==unmapped["diagnostic_summary"]["erq_query_result"]=="rank_miss_at_1"
    assert pos["diagnostic_summary"]["top_candidate_relevance_mismatch"]=="supported"
    assert neg["diagnostic_summary"]["top_candidate_relevance_mismatch"]=="supported"
    assert unmapped["diagnostic_summary"]["top_candidate_relevance_mismatch"]=="unresolved"
    for result in [pos,neg,unmapped]:
        assert result["reporting_comparison"]["same_facts_in_all_modes"] is True
        assert result["reporting_comparison"]["per_mode_input_facts_sha256"]=={k:result["input_facts_sha256"] for k in ["aggregate_only","ordinary_disaggregated","cmpa_linked"]}

    joint_pos=next(x for x in pos["diagnostic_records"] if x["diagnosis_id"]=="CMPA-DIAG-DE-ERQ-TOP-CANDIDATE-RELEVANCE-MISMATCH")
    joint_neg=next(x for x in neg["diagnostic_records"] if x["diagnosis_id"]=="CMPA-DIAG-DE-ERQ-TOP-CANDIDATE-RELEVANCE-MISMATCH")
    joint_unmapped=next(x for x in unmapped["diagnostic_records"] if x["diagnosis_id"]=="CMPA-DIAG-DE-ERQ-TOP-CANDIDATE-RELEVANCE-MISMATCH")
    assert joint_pos["dominant_candidate_assignment_hypothesis_id"]=="ASG-B-CURRENT"
    assert joint_pos["dominant_candidate_representation_id"]=="REP-B-CURRENT" and joint_pos["dominant_candidate_erq_rank"]==1 and joint_pos["dominant_candidate_relevance_judgement"]==0
    assert joint_pos["erq_top_ranked_representation_id"]=="REP-B-CURRENT"
    assert joint_pos["candidate_to_representation_links"][1]["assignment_hypothesis_id"]=="ASG-A-CURRENT"
    assert joint_pos["candidate_to_representation_links"][1]["representation_id"]=="REP-A-CURRENT" and joint_pos["candidate_to_representation_links"][1]["erq_rank"]==2 and joint_pos["candidate_to_representation_links"][1]["erq_relevance_judgement"]==1
    assert "descriptive_only" in joint_pos["DE"]["entropy_role"] and "does not determine" in joint_pos["interpretation"].lower()
    assert joint_unmapped["dominant_candidate_assignment_hypothesis_id"]=="ASG-B-CURRENT"
    assert joint_unmapped["dominant_candidate_representation_id"] is None
    assert joint_unmapped["status"]=="unresolved"
    assert "top_candidate_has_no_declared_candidate_to_representation_mapping" in joint_unmapped["unresolved_reasons"]
    assert joint_unmapped["candidate_to_representation_links"][0]["mapping_status"]=="missing"
    assert joint_unmapped["candidate_to_representation_links"][1]["mapping_status"]=="mapped"
    assert joint_unmapped["DE"]==joint_pos["DE"]
    assert "EV-DE-CANDIDATE-DISTRIBUTION" in joint_pos["evidence_refs"] and "EV-DE-CANDIDATE-DISTRIBUTION" in joint_neg["evidence_refs"]

    numeric_checks={
        "SCI_all_five_is_0_78":math.isclose(pos["metric_outputs"]["SCI_all_five"],0.78,abs_tol=1e-10),
        "SCI_lineage_collapsed_is_two_thirds":math.isclose(pos["metric_outputs"]["SCI_after_source_lineage_collapse"],2/3,abs_tol=1e-10),
        "SCI_A_only_is_0_8":math.isclose(pos["metric_outputs"]["SCI_after_lineage_collapse_and_A_only"],0.8,abs_tol=1e-10),
        "DE_is_expected":math.isclose(pos["metric_outputs"]["DE_normalized"],0.28639695711595625,abs_tol=1e-10),
        "ERQ_is_expected":pos["metric_outputs"]["ERQ"]["Hit@1"]==0 and pos["metric_outputs"]["ERQ"]["Hit@2"]==1 and math.isclose(pos["metric_outputs"]["ERQ"]["MRR"],0.5,abs_tol=1e-10)
    }
    if not all(numeric_checks.values()): raise AssertionError(f"Metric reproduction checks failed: {numeric_checks}")

    payload={
        "protocol_version":VERSION,
        "positive_case":pos,
        "negative_case":neg,
        "unmapped_case":unmapped,
        "tests":{
            "positive_merge_supported":True,"negative_merge_unresolved":True,
            "lineage_detected_both_paired_cases":True,"temporal_change_supported_both_paired_cases":True,
            "metric_scores_identical_across_all_three_scenarios":True,"ERQ_order_and_relevance_judgements_identical_across_all_three_scenarios":True,
            "resolver_cluster_unchanged_across_paired_evidence_states":True,
            "erq_diagnostic_reproduced_all_scenarios":True,
            "top_candidate_relevance_mismatch_supported_when_mapping_exists":True,
            "top_candidate_relevance_mismatch_unresolved_when_mapping_missing":True,
            "reverse_pointer_does_not_substitute_for_candidate_mapping":True,
            "paired_evidence_state_delta_validated":True,"unmapped_case_changes_only_candidate_mapping_edge":True,
            "same_facts_digest_across_reporting_modes":True,
            "all_A_assignments_have_no_inherited_assertion_validity_in_all_cases":all(temporal_identity_checks.values()),
            "all_B_assignments_have_no_unsupported_temporal_bounds_in_all_cases":all(temporal_identity_checks.values()),
            "old_profile_assignment_persists_after_assertion_expiry_in_all_cases":all(temporal_identity_checks.values()),
            "expired_old_affiliation_is_not_current_at_query_date_in_all_cases":all(temporal_identity_checks.values()),
            "current_assignment_has_no_copied_affiliation_start_in_all_cases":all(temporal_identity_checks.values()),
            "assignment_recorded_at_is_separate_from_query_observation_as_of":all(temporal_identity_checks.values()),
            "complete_positive_diagnostic_records_match_golden":True,
            "complete_negative_diagnostic_records_match_golden":True,
            "complete_unmapped_diagnostic_records_match_golden":True,
            **numeric_checks
        }
    }
    expected_path=HERE/f"DIO-MF-CMPA-Expected-Diagnostics-v{VERSION}.json"
    if args.write_expected:
        expected_path.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
        print(f"Updated golden expected output: {expected_path.name}")
    else:
        if not expected_path.exists(): raise FileNotFoundError(f"Golden expected-output file is missing: {expected_path.name}")
        golden=json.loads(expected_path.read_text(encoding="utf-8"))
        for label,actual in [("positive_case",pos),("negative_case",neg),("unmapped_case",unmapped)]:
            expected_case=golden[label]
            if actual["diagnostic_records"] != expected_case["diagnostic_records"]:
                actual_by_id={r["diagnosis_id"]:r for r in actual["diagnostic_records"]}
                expected_by_id={r["diagnosis_id"]:r for r in expected_case["diagnostic_records"]}
                for did in sorted(set(actual_by_id)|set(expected_by_id)):
                    if actual_by_id.get(did)!=expected_by_id.get(did):
                        raise AssertionError(f"Complete {label} diagnostic record differs from golden output: {did}; full record comparison includes evidence_refs.")
                raise AssertionError(f"Complete {label} diagnostic record list/order differs from golden output.")
            if actual["metric_outputs"] != expected_case["metric_outputs"] or actual["diagnostic_summary"] != expected_case["diagnostic_summary"]:
                raise AssertionError(f"{label}: metric outputs or diagnostic summary differ from golden output.")
        if golden.get("protocol_version")!=VERSION:
            raise AssertionError("Golden expected-output version does not match script version.")
        print("PASS: complete diagnostic records match golden output for all three scenarios, including every evidence_refs field.")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__": main()