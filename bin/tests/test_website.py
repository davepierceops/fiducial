"""Static acceptance checks for docs/plans/website-production.md.

Boundary: source and Pages staging contract, with no mocked dependencies.
These checks do not establish rendering, keyboard usability, font loading or
live delivery. The plan assigns browser/staging checks separately and excludes
live delivery from local checks. Re-run on landing-page changes.
"""

from html.parser import HTMLParser
from pathlib import Path
import re
import shlex
import unittest

ROOT = Path(__file__).resolve().parents[2]
ASSETS = {
    "index.html", "favicon.svg", "fiducial.svg", "lato-400.woff2",
    "lato-700.woff2", "ibm-plex-mono-400.woff2",
    "lato-LICENSE.txt", "ibm-plex-mono-LICENSE.txt",
}
PUBLIC_URL = "https://davepierceops.github.io/fiducial/"
REPO_URL = "https://github.com/davepierceops/fiducial"


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.elements = []
        self.sections = []
        self.section = None
        self.svgs = []
        self.svg = None
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.elements.append((tag, attrs))
        if tag == "section":
            self.section = {"text": [], "links": []}
            self.sections.append(self.section)
        if tag == "a" and self.section is not None:
            self.section["links"].append(attrs.get("href"))
        if tag == "svg":
            self.svg = {"attrs": attrs, "text": []}
            self.svgs.append(self.svg)

    def handle_endtag(self, tag):
        if tag == "section":
            self.section = None
        if tag == "svg":
            self.svg = None

    def handle_data(self, data):
        if self.section is not None:
            self.section["text"].append(data)
        if self.svg is not None:
            self.svg["text"].append(data)


class TestWebsite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (ROOT / "site/index.html").read_text()
        cls.page = Page(cls.source)

    def test_four_sections_and_distinct_review_responsibilities(self):
        self.assertEqual(len(self.page.sections), 4)
        intro = " ".join(" ".join(self.page.sections[0]["text"]).split()).lower()
        self.assertRegex(intro, r"two agents.*independently review")
        self.assertIn("spec", intro)
        self.assertRegex(intro, r"other.*wrong.*test passes")

    def test_final_story_links_specific_fix_and_open_proposal(self):
        story = self.page.sections[-1]
        self.assertIn(REPO_URL + "/pull/207", story["links"])
        self.assertIn(REPO_URL + "/issues/470", story["links"])
        text = " ".join(" ".join(story["text"]).split()).lower()
        self.assertRegex(text, r"open proposal")

    def test_diagram_exposes_human_and_agent_roles(self):
        diagrams = [svg for svg in self.page.svgs
                    if svg["attrs"].get("role") == "img"
                    and svg["attrs"].get("aria-labelledby")]
        self.assertTrue(any(all(label in " ".join(svg["text"])
                                for label in ("Humans", "Spec writer", "Test designer"))
                            for svg in diagrams), "Missing accessible role diagram")

    def test_page_has_no_runtime_or_remote_resources(self):
        for tag, attrs in self.page.elements:
            self.assertNotEqual(tag, "script")
            self.assertFalse(any(key.startswith("on") for key in attrs))
            if "src" in attrs:
                self.assertNotRegex(attrs["src"], r"^(?:https?:)?//")
            if tag == "link" and attrs.get("rel") in {"stylesheet", "preconnect"}:
                self.fail("Page must use inline CSS and local fonts")
        for url in re.findall(r"url\(\s*['\"]?([^)'\"\s]+)", self.source):
            self.assertNotRegex(url, r"^(?:https?:)?//")

    def test_brand_and_font_assets_are_local_and_nonempty(self):
        for name in ASSETS - {"index.html"}:
            with self.subTest(asset=name):
                path = ROOT / "site" / name
                self.assertTrue(path.is_file(), name)
                self.assertFalse(path.is_symlink(), name)
                if path.is_file():
                    self.assertGreater(path.stat().st_size, 0)
                if not name.endswith(".txt"):
                    self.assertTrue(name in self.source, f"Unreferenced asset: {name}")

    def test_canonical_and_sharing_metadata_are_preserved(self):
        self.assertTrue(any(tag == "link" and attrs.get("rel") == "canonical"
                            and attrs.get("href") == PUBLIC_URL
                            for tag, attrs in self.page.elements))
        metadata = {attrs.get("property", attrs.get("name")): attrs.get("content")
                    for tag, attrs in self.page.elements if tag == "meta"}
        self.assertEqual(metadata.get("og:url"), PUBLIC_URL)
        for key in ("description", "og:title", "og:description", "twitter:card",
                    "twitter:title", "twitter:description"):
            self.assertTrue(metadata.get(key), key)

    def test_pages_stages_only_the_required_public_files(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text()
        loop = re.search(r"for source in\s+(.+?);\s*do", workflow, re.S)
        self.assertIsNotNone(loop, "Pages must keep an explicit staging list")
        staged = shlex.split(loop.group(1).replace("\\\n", " "))
        self.assertCountEqual(staged, ["site/" + name for name in ASSETS])
        self.assertIn('test -f "$source" && test ! -L "$source"', workflow)
        self.assertIn('install -m 644 "$source" _site/', workflow)


if __name__ == "__main__":
    unittest.main()
