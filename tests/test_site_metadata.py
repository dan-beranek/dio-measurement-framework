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

    def test_global_methodology_navigation_uses_location_on_local_subpages(self):
        pages = build.render_site(
            self.framework, self.metrics, self.methods, self.config,
            self.registry, self.records
        )
        home_nav = pages["index.html"].split("</nav>", 1)[0]
        self.assertIn('aria-current="page"', home_nav)
        for path, page in pages.items():
            if path == "index.html" or not path.endswith(".html"):
                continue
            with self.subTest(path=path):
                nav = page.split("</nav>", 1)[0]
                self.assertIn('aria-current="location"', nav)
                self.assertNotIn('aria-current="page"', nav)

    def test_sitemap_is_valid_xml(self):
        outputs = generate_discovery(
            self.framework, self.metrics, self.methods, self.config, self.records
        )
        root = ElementTree.fromstring(outputs["sitemap.xml"])
        self.assertEqual(root.tag, "{http://www.sitemaps.org/schemas/sitemap/0.9}urlset")


if __name__ == "__main__":
    unittest.main()
