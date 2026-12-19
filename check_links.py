"""Fail if any internal link or asset in site/ points to a file that doesn't exist."""
from html.parser import HTMLParser
from pathlib import Path
import sys

SITE = Path("site")

class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.links.append(value)


def target_exists(page, link):
    link = link.split("#")[0].split("?")[0]
    if not link or link.startswith(("http:", "https:", "mailto:", "tel:", "//")):
        return True                        # external or same-page link: skip
    base = SITE if link.startswith("/") else page.parent
    path = base / link.lstrip("/")
    # /writing/ -> writing/index.html, /cv -> cv.html (like Cloudflare serves them)
    candidates = [path, path / "index.html", path.with_suffix(".html")]
    return any(p.is_file() for p in candidates)


broken = []
for page in SITE.rglob("*.html"):
    collector = LinkCollector()
    collector.feed(page.read_text())
    for link in collector.links:
        if not target_exists(page, link):
            broken.append(f"{page}: {link}")

if broken:
    print("Broken links:\n  " + "\n  ".join(broken))
    sys.exit(1)                            # non-zero exit = failed check
print("All internal links OK")
