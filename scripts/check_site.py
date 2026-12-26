"""Fail the build if index.html points to a missing file or section."""
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = set(), []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        for name in ("src", "href"):
            if attrs.get(name):
                self.links.append(attrs[name])
        if attrs.get("data-open"):
            self.links.append("#" + attrs["data-open"])


page = Page()
page.feed((ROOT / "index.html").read_text(encoding="utf-8"))

errors = []
for link in page.links:
    if link.startswith(("http:", "https:", "mailto:", "data:")):
        continue
    if link.startswith("#"):
        if link[1:] not in page.ids:
            errors.append(f"No section with the id {link}")
    elif not (ROOT / link).is_file():
        errors.append(f"Missing file: {link}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"Checked {len(page.links)} links. All local files and sections exist.")
