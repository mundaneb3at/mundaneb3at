"""Offline link checks for the profile README (stdlib only, no network).

Standalone: every link is https, every image has alt text, every relative link resolves.
Next to the sibling repos (one folder per repo, as they are staged): every link into one of
this account's repos must name the branch that repo is on and a file that exists in it.
Run: python -m unittest discover -s tests -v
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
README = (REPO / "README.md").read_text(encoding="utf-8")
ACCOUNT = "mundaneb3at"
LINKS = re.findall(r"\]\(([^)\s]+)\)", README) + re.findall(r'(?:src|srcset|href)="([^"]+)"', README)
OWN = re.compile(
    rf"^https://(?:github\.com/{ACCOUNT}/(?P<r1>[\w.-]+)/blob/(?P<b1>[\w.-]+)/(?P<p1>\S+)"
    rf"|raw\.githubusercontent\.com/{ACCOUNT}/(?P<r2>[\w.-]+)/(?P<b2>[\w.-]+)/(?P<p2>\S+))$"
)


def sibling_branch(repo_dir: Path) -> str | None:
    head = repo_dir / ".git" / "HEAD"
    if not head.is_file():
        return None
    m = re.match(r"ref: refs/heads/(\S+)", head.read_text(encoding="utf-8").strip())
    return m.group(1) if m else None


class StandaloneTests(unittest.TestCase):
    def test_readme_has_links(self):
        self.assertGreater(len(LINKS), 5)

    def test_absolute_links_are_https(self):
        for link in LINKS:
            if "://" in link:
                with self.subTest(link=link):
                    self.assertTrue(link.startswith("https://"))

    def test_every_image_has_alt_text(self):
        for tag in re.findall(r"<img\b[^>]*>", README):
            with self.subTest(tag=tag[:60]):
                self.assertRegex(tag, r'alt="[^"]+"')
        for alt in re.findall(r"!\[([^\]]*)\]\(", README):
            self.assertTrue(alt.strip())

    def test_relative_links_resolve(self):
        for link in LINKS:
            if "://" in link or link.startswith(("#", "mailto:")):
                continue
            with self.subTest(link=link):
                self.assertTrue((REPO / link.split("#")[0]).exists())


class SiblingRepoTests(unittest.TestCase):
    def test_links_into_own_repos_hit_a_real_file_on_the_right_branch(self):
        checked = 0
        for link in LINKS:
            m = OWN.match(link)
            if not m:
                continue
            repo = m.group("r1") or m.group("r2")
            branch = m.group("b1") or m.group("b2")
            rel = (m.group("p1") or m.group("p2")).split("#")[0]
            sibling = REPO.parent / repo
            if not sibling.is_dir():
                continue
            checked += 1
            with self.subTest(link=link):
                self.assertEqual(sibling_branch(sibling), branch, f"{repo} is not on {branch}")
                self.assertTrue((sibling / rel).is_file(), f"{repo}/{rel} missing")
        if checked == 0:
            self.skipTest("sibling repos are not checked out next to this one")


if __name__ == "__main__":
    unittest.main()
