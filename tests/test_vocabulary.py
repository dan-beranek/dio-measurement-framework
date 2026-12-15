import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_vocabulary import BASE, build


class DIOMFVocabularyBuildTests(unittest.TestCase):
    def test_rdf_serializations_use_the_same_absolute_term_uris(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            build(root, output)
            turtle = (output / "vocabulary.ttl").read_text(encoding="utf-8")
            jsonld = json.loads((output / "vocabulary.jsonld").read_text(encoding="utf-8"))

        term_ids = {
            "MetricSpecification",
            "hasMetricSpecification",
            "hasSpecificationStatus",
            "usesMethod",
            "relatedMetric",
        }
        graph = jsonld["@graph"]
        nodes = {node["@id"]: node for node in graph if node.get("@id", "").startswith(BASE + "#")}
        self.assertEqual(set(nodes), {BASE + "#" + term for term in term_ids})
        self.assertFalse(any(node["@id"].startswith("#") for node in graph))
        for term in term_ids:
            uri = BASE + "#" + term
            self.assertIn("dio-mf:" + term, turtle)
            self.assertIn(uri, nodes)
        self.assertEqual(
            nodes[BASE + "#usesMethod"]["rdfs:range"]["@id"],
            "https://schema.org/DefinedTerm",
        )
        self.assertEqual(
            nodes[BASE + "#hasSpecificationStatus"]["rdfs:range"]["@id"],
            "http://www.w3.org/2001/XMLSchema#string",
        )
        self.assertEqual(
            nodes[BASE + "#relatedMetric"]["rdfs:range"]["@id"],
            BASE + "#MetricSpecification",
        )
        status_node = nodes[BASE + "#hasSpecificationStatus"]
        self.assertEqual(
            status_node["skos:example"],
            [{"@value": value} for value in [
                "candidate",
                "operationalization_required",
                "experimental",
                "operational",
                "validated_for_declared_scope",
            ]],
        )
        self.assertIn('skos:example "candidate"', turtle)
        self.assertEqual(
            graph[0]["dct:title"],
            {"@value": "DIO Measurement Methodology Vocabulary", "@language": "en"},
        )


if __name__ == "__main__":
    unittest.main()
