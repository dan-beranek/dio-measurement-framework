import json
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build
from site_metadata import generate_discovery, render_head


class SiteMetadataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (cls.framework, cls.metrics, cls.methods, cls.references, cls.primary,
         cls.records, cls.registry) = build.load_and_validate()
        cls.config = build.load_site_config()

    def test_discovery_outputs_are_complete_and_domain_scoped(self):
        outputs = generate_discovery(
            self.framework, self.metrics, self.methods, self.config, self.records
        )
        for path in ("robots.txt", "sitemap.xml", "llms.txt", "llms-full.txt",
                     ".well-known/ard.json", ".well-known/ai-catalog.json",
                     "favicon.svg", "site.webmanifest"):
            self.assertIn(path, outputs)
            self.assertTrue(outputs[path])
        self.assertIn("https://method.danielberanek.cz/sitemap.xml", outputs["robots.txt"])
        self.assertIn("https://method.danielberanek.cz/", outputs["sitemap.xml"])
        self.assertNotIn("https://vocab.danielberanek.cz/", outputs["sitemap.xml"])
        ard = json.loads(outputs[".well-known/ard.json"])
        catalog = json.loads(outputs[".well-known/ai-catalog.json"])
        self.assertGreaterEqual(len(ard["entries"]), 4)
        self.assertEqual(len(ard["entries"]), len(catalog["entries"]))
        self.assertIn("Cross-Metric Pattern Analysis", outputs["llms-full.txt"])

    def test_every_page_head_has_canonical_social_and_jsonld_metadata(self):
        head = render_head(self.config, "Metric catalogue", "Description", "/metrics/")
        self.assertIn('property="og:url"', head)
        self.assertIn('property="og:image"', head)
        self.assertIn('name="twitter:card"', head)
        self.assertIn('type="application/ld+json"', head)
        self.assertIn("https://orcid.org/0009-0004-0050-0264", head)
        self.assertIn("https://method.danielberanek.cz/metrics/", head)

    def test_head_advertises_domain_discovery_and_image_alternatives(self):
        head = render_head(self.config, "Metric catalogue", "Description", "/metrics/")
        self.assertIn('rel="ard" href="/.well-known/ard.json"', head)
        self.assertIn('rel="ai-catalog" href="/.well-known/ai-catalog.json"', head)
        self.assertIn('property="og:image:alt"', head)
        self.assertIn('name="twitter:image:alt"', head)

    def test_catalogue_pages_use_the_shared_page_hero(self):
        pages = build.render_site(
            self.framework, self.metrics, self.methods, self.config,
            self.registry, self.records
        )
        expected = {
            "metrics/index.html": ("Metric architecture", "Metric catalogue"),
            "methods/index.html": ("Calculation layer", "Mathematical and computational methods"),
        }
        for path, (kicker, title) in expected.items():
            with self.subTest(path=path):
                page = pages[path]
                self.assertIn('<section class="page-hero">', page)
                self.assertIn(f'<p class="page-hero-kicker">{kicker}</p>', page)
                self.assertIn(f'<h1>{title}</h1>', page)
                self.assertIn('<p class="page-hero-lead">', page)

    def test_methodology_identity_and_page_specific_seo_metadata(self):
        pages = build.render_site(
            self.framework, self.metrics, self.methods, self.config,
            self.registry, self.records
        )
        self.assertEqual(self.config["site_name"], "DIO Measurement Methodology")
        self.assertIn("DIO Measurement Methodology", pages["index.html"])
        self.assertIn("DIO Methodology</title>", pages["index.html"])
        descriptions = []
        for path, page in pages.items():
            if not path.endswith(".html"):
                continue
            start = page.find('<meta name="description" content="')
            self.assertGreaterEqual(start, 0, path)
            end = page.find('">', start)
            descriptions.append(page[start:end])
            self.assertIn('property="og:description"', page, path)
            self.assertIn('name="twitter:description"', page, path)
        metric_pages = [pages[f"metrics/{m['slug']}/index.html"] for m in self.metrics]
        metric_descriptions = []
        for page in metric_pages:
            start = page.find('<meta name="description" content="')
            end = page.find('">', start)
            metric_descriptions.append(page[start:end])
        self.assertEqual(len(metric_descriptions), len(set(metric_descriptions)))
        self.assertTrue(all("DIO Measurement Framework" not in page for page in pages.values()))
        head = render_head(self.config, "Metric catalogue", "Specific description", "/metrics/")
        self.assertIn('"name":"DIO Measurement Methodology"', head)
        self.assertIn("https://github.com/dan-beranek/dio-measurement-framework", head)
        for path, page in pages.items():
            if path.endswith(".html"):
                self.assertIn('name="keywords"', page, path)
                self.assertIn('name="dio-odi:keyword-profile"', page, path)
                self.assertIn('name="dio-odi:keyword-registry-version" content="2.13.3"', page, path)
                self.assertIn('data-dio-odi-keyword-surface="true"', page, path)
        keyword_metadata = build.load_keyword_surface_profiles(self.config)["manifest"]
        self.assertEqual(len(keyword_metadata["artifacts"]), 18)
        self.assertEqual(keyword_metadata["keyword_registry"]["registry_version"], "2.13.3")
        self.assertEqual(keyword_metadata["keyword_registry"]["source_sha256"], "8f2579405462281f9a1f1dc24e2d703720e7b65a1e046af9f94fc5d4ec28bf2e")
        self.assertEqual(keyword_metadata["artifacts"][0]["keywords"][:6], [
            "Digital Identity Optimization", "DIO", "Ontology of Digital Identity",
            "ODI", "digital identity", "identity reconstruction"
        ])

    def test_versioned_publication_views_have_distinct_keyword_surface_profiles(self):
        profiles = build.load_keyword_surface_profiles(self.config)
        by_path = profiles["by_path"]
        expected = {
            "publications/dio-measurement-framework/0.1.0/index.html": (
                "measurement-methodology-preprint-0-1-0-overview",
                "/publications/dio-measurement-framework/0.1.0/",
            ),
            "publications/dio-measurement-framework/0.1.0/full-text/index.html": (
                "measurement-methodology-preprint-0-1-0-full-text",
                "/publications/dio-measurement-framework/0.1.0/full-text/",
            ),
        }
        for path, (profile_id, canonical_path) in expected.items():
            with self.subTest(path=path):
                metadata = by_path[path]
                self.assertEqual(metadata["profile_id"], profile_id)
                self.assertEqual(metadata["registry_version"], "2.13.3")
                self.assertNotIn("K6 Semantic Connectome", metadata["keywords"])
                page = build.html_page(
                    title=profile_id,
                    body="<main>Publication page metadata test</main>",
                    site_config=self.config,
                    active_page="publications",
                    canonical_path=canonical_path,
                    keyword_metadata=metadata,
                )
                self.assertIn(f'name="dio-odi:keyword-profile" content="{profile_id}"', page)
                self.assertIn('name="dio-odi:keyword-registry-version" content="2.13.3"', page)
                self.assertIn('data-dio-odi-keyword-surface="true"', page)

        artifact_ids = {item["id"] for item in profiles["manifest"]["artifacts"]}
        self.assertIn("measurement-methodology-preprint-0-1-0-overview", artifact_ids)
        self.assertIn("measurement-methodology-preprint-0-1-0-full-text", artifact_ids)


    def test_method_catalogue_exposes_stable_individual_identifiers(self):
        pages = build.render_site(
            self.framework, self.metrics, self.methods, self.config,
            self.registry, self.records
        )
        page = pages["methods/index.html"]
        self.assertIn('id="method-catalogue"', page)
        self.assertIn('data-dio-mf-method-identifiers="true"', page)
        start = page.index('<script type="application/ld+json" data-dio-mf-method-identifiers="true">')
        start = page.index(">", start) + 1
        end = page.index("</script>", start)
        payload = json.loads(page[start:end])
        terms = [node for node in payload["@graph"] if node.get("@type") == "DefinedTerm"]
        self.assertEqual(len(terms), len(self.methods))
        expected_ids = {
            f'{self.config["site_url"].rstrip("/")}/methods/#method-{method["id"]}'
            for method in self.methods
        }
        self.assertEqual({term["@id"] for term in terms}, expected_ids)
        for method in self.methods:
            self.assertIn(f'id="method-{method["id"]}"', page)

    def test_czech_method_catalogue_uses_the_same_stable_identifiers(self):
        locale_methods = build.read_json(ROOT / "locales" / "cs" / "methods.json")["methods"]
        pages = build.render_czech_site(
            build.read_json(ROOT / "locales" / "cs" / "framework.json"),
            build.read_json(ROOT / "locales" / "cs" / "metric-specifications.json")["metrics"],
            locale_methods,
            self.config,
        )
        page = pages["cs/methods/index.html"]
        self.assertIn('id="method-catalogue"', page)
        for method in locale_methods:
            self.assertIn(f'id="method-{method["id"]}"', page)
            self.assertIn(
                f'https://method.danielberanek.cz/methods/#method-{method["id"]}',
                page,
            )

    def test_paired_language_switches_point_to_equivalent_page_routes(self):
        english_pages = build.render_site(
            self.framework, self.metrics, self.methods, self.config,
            self.registry, self.records
        )
        locale_framework = build.read_json(ROOT / "locales" / "cs" / "framework.json")
        locale_metrics = build.read_json(ROOT / "locales" / "cs" / "metric-specifications.json")["metrics"]
        locale_methods = build.read_json(ROOT / "locales" / "cs" / "methods.json")["methods"]
        czech_pages = build.render_czech_site(
            locale_framework, locale_metrics, locale_methods, self.config
        )
        english_pages, czech_pages = build.add_paired_language_switches(
            english_pages, czech_pages, self.config["site_url"]
        )

        paired_paths = (
            "index.html",
            "metrics/index.html",
            "metrics/semantic-coherence-index/index.html",
            "methods/index.html",
        )
        for path in paired_paths:
            route = "/" if path == "index.html" else "/" + path[:-len("index.html")]
            english = english_pages[path]
            czech = czech_pages["cs/" + path]
            english_switch = english.split('<nav class="language-switch"', 1)[1].split("</nav>", 1)[0]
            czech_switch = czech.split('<nav class="language-switch"', 1)[1].split("</nav>", 1)[0]
            with self.subTest(path=path):
                self.assertIn(f'href="{self.config["site_url"].rstrip("/") + route}" hreflang="en" lang="en" aria-current="page"', english_switch)
                self.assertIn(f'href="{self.config["site_url"].rstrip("/") + "/cs" + route}" hreflang="cs" lang="cs"', english_switch)
                self.assertIn(f'href="{self.config["site_url"].rstrip("/") + route}" hreflang="en" lang="en"', czech_switch)
                self.assertIn(f'href="{self.config["site_url"].rstrip("/") + "/cs" + route}" hreflang="cs" lang="cs" aria-current="page"', czech_switch)
                self.assertEqual(english.count('class="language-switch"'), 1)
                self.assertEqual(czech.count('class="language-switch"'), 1)
                self.assertIn('hreflang="cs"', english)
                self.assertIn('hreflang="en"', czech)

    def test_global_methodology_navigation_uses_location_on_local_subpages(self):
        home_nav = build.render_primary_navigation(self.config, "/")
        local_nav = build.render_primary_navigation(self.config, "/metrics/semantic-coherence-index/")
        self.assertIn('aria-current="page"', home_nav)
        self.assertIn('aria-current="location"', local_nav)
        self.assertNotIn('aria-current="page"', local_nav)

    def test_czech_metric_and_method_names_preserve_canonical_english_labels(self):
        canonical_metrics = {item["id"]: item["name"] for item in self.metrics}
        canonical_methods = {item["id"]: item["name"] for item in self.methods}
        locale_catalogue = build.read_json(ROOT / "locales" / "cs" / "metrics.json")["metrics"]
        locale_metrics = build.read_json(ROOT / "locales" / "cs" / "metric-specifications.json")["metrics"]
        locale_methods = build.read_json(ROOT / "locales" / "cs" / "methods.json")["methods"]

        for item in locale_catalogue + locale_metrics:
            with self.subTest(metric=item["id"], locale_record="catalogue/specification"):
                self.assertTrue(item["name"].startswith(canonical_metrics[item["id"]] + " ("))
        for item in locale_methods:
            with self.subTest(method=item["id"]):
                self.assertTrue(item["name"].startswith(canonical_methods[item["id"]] + " ("))

        pages = build.render_czech_site(
            build.read_json(ROOT / "locales" / "cs" / "framework.json"),
            locale_metrics,
            locale_methods,
            self.config,
        )
        for metric in locale_metrics:
            with self.subTest(metric=metric["id"], rendered_page=True):
                page = pages[f'cs/metrics/{metric["slug"]}/index.html']
                self.assertIn(f'<h1>{metric["name"]}</h1>', page)
        methods_page = pages["cs/methods/index.html"]
        for method in locale_methods:
            with self.subTest(method=method["id"], rendered_page=True):
                self.assertIn(f'<h2>{method["name"]}</h2>', methods_page)

    def test_czech_full_text_uses_canonical_metric_and_method_names(self):
        manuscript = (
            ROOT / "publications" / "DIO-MF-Preprint-Draft-0.1.0-Revision-10.cs.md"
        ).read_text(encoding="utf-8")
        for identifier, name in (
            ("SCI", "Semantic Coherence Index"),
            ("DE", "Disambiguation Entropy"),
            ("GAS", "Graph Authority Score"),
            ("IC", "Invariance Coefficient"),
            ("LCD", "Local Cluster Density"),
            ("PPR", "Personalized PageRank Reachability"),
            ("NMC", "Neighborhood Message Coherence"),
            ("ERQ", "Entity Retrieval Quality"),
            ("CLC", "Cross-Layer Consistency"),
            ("ABI", "Attention Binding Indicator"),
            ("NME", "Neighborhood Message Entropy"),
            ("LCov", "Layer Coverage"),
        ):
            with self.subTest(metric=identifier):
                self.assertIn(name, manuscript)
        for name in (
            "Cosine Similarity",
            "Shannon Entropy",
            "Personalized PageRank",
            "Eigenvector Centrality",
            "Graph Neural Network Message Passing",
            "Graph Density",
        ):
            with self.subTest(method=name):
                self.assertIn(name, manuscript)

    def test_stylesheet_url_uses_content_hash_for_cache_invalidation(self):
        pages = build.render_site(
            self.framework, self.metrics, self.methods, self.config,
            self.registry, self.records
        )
        expected_asset = f"assets/site.css?v={build.CSS_VERSION}"
        self.assertEqual(pages["assets/site.css"], build.CSS)
        for path, page in pages.items():
            if path.endswith(".html"):
                with self.subTest(path=path):
                    self.assertIn(expected_asset, page)

    def test_publication_representation_button_labels_are_centered(self):
        css = build.CSS
        selector = ".publication-card .publication-format-button {"
        self.assertIn(selector, css)
        button_rule = css.split(selector, 1)[1].split("}", 1)[0]
        for declaration in (
            "align-items: center;",
            "justify-content: center;",
            "text-align: center;",
        ):
            with self.subTest(declaration=declaration):
                self.assertIn(declaration, button_rule)

    def test_sitemap_is_valid_xml(self):
        outputs = generate_discovery(
            self.framework, self.metrics, self.methods, self.config, self.records
        )
        root = ElementTree.fromstring(outputs["sitemap.xml"])
        self.assertEqual(root.tag, "{http://www.sitemaps.org/schemas/sitemap/0.9}urlset")


if __name__ == "__main__":
    unittest.main()
