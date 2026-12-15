#!/usr/bin/env python3
"""Check local links in the team host matrix."""

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
HOSTS = ROOT / "docs/team-candidate-hosts.md"
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)\)")


class TeamHostsDocsTest(unittest.TestCase):
    def test_local_links_resolve_inside_the_repository(self):
        for doc in (HOSTS,):
            with self.subTest(doc=doc.name):
                links = LINK.findall(doc.read_text(encoding="utf-8"))
                self.assertTrue(links, f"{doc.name}: no source links")
                for link in links:
                    target = urlsplit(link)
                    if target.scheme or target.netloc:
                        continue
                    resolved = (doc.parent / unquote(target.path or doc.name)).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT), f"{doc.name}: {link} leaves the repo")
                    self.assertTrue(resolved.exists(), f"{doc.name}: {link} does not exist")


if __name__ == "__main__":
    unittest.main()
