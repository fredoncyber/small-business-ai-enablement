"""Check local Markdown links and staged HTML asset references."""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id" and value:
                if value in self.ids:
                    raise ValueError(f"Duplicate HTML id: {value}")
                self.ids.add(value)
            if key in ("href", "src") and value:
                self.links.append(value)


def validate():
    for doc in [ *ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"),
                *(ROOT / "workshop").rglob("*.md"), *(ROOT / "templates").rglob("*.md")]:
        for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            u = urlsplit(target)
            if not u.scheme and not u.netloc and u.path:
                if not (doc.parent / unquote(u.path)).exists():
                    raise ValueError(f"{doc}: missing {target}")
    for folder in ("web", "public"):
        base = ROOT / folder
        if not base.exists():
            continue
        pages = {}
        for doc in base.glob("*.html"):
            parser = Assets()
            parser.feed(doc.read_text(encoding="utf-8"))
            pages[doc.resolve()] = parser
        for doc, parser in pages.items():
            for link in parser.links:
                u = urlsplit(link)
                if u.scheme or u.netloc:
                    continue
                target = (doc.parent / unquote(u.path)).resolve() if u.path else doc
                if not target.is_relative_to(base.resolve()) or not target.exists():
                    raise ValueError(f"{doc}: missing or out-of-scope {link}")
                if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
                    raise ValueError(f"{doc}: missing fragment {link}")
    print("Local documentation and HTML references passed")


if __name__ == "__main__":
    validate()
