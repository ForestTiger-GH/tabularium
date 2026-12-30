"""Check local navigation without crawling links inside source publications."""
from pathlib import Path
import re
import sys
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from corpus_paths import CBR_NETWORK, DATA, REGISTRY, require_layout


def navigation_files():
    for name in ("README.md", "AGENTS.md", "NOTICE.md",
                 ".madar-workspace/work/publication-monitor/README.md",
                 f"{REGISTRY}/corporate-disclosures.md",
                 f"{CBR_NETWORK}/bank-offices.md", f"{CBR_NETWORK}/territorial-offices.md"):
        yield ROOT / name
    for name in ("README.md", "AGENTS.md"):
        yield from (ROOT / DATA).rglob(name)


class CorpusNavigation(unittest.TestCase):
    def test_local_links(self):
        require_layout(ROOT)
        for document in navigation_files():
            text = document.read_text(encoding="utf-8-sig")
            for link in re.findall(r"\]\(([^)]+)\)", text):
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(document=document.relative_to(ROOT), link=link):
                    target = (document.parent / unquote(url.path)).resolve()
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.exists(), str(target))
                    if url.path.endswith("/"):
                        self.assertTrue(target.is_dir())


if __name__ == "__main__":
    unittest.main()
