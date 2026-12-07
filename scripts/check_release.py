"""Check local portfolio routes, anchors, and sitemap entries before a release."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://alextraynham.com"
HOST = urlsplit(BASE).netloc
ALIASES = {"/resume": "/alex-traynham-resume.pdf"}


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = []
        self.references = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        for key in ("href", "src", "poster"):
            if attrs.get(key):
                self.references.append(attrs[key])


def route(resource):
    path = ROOT / ALIASES.get(resource, resource).lstrip("/")
    if path.is_dir():
        return path / "index.html"
    if not path.suffix:
        return path.with_suffix(".html")
    return path


def main():
    docs = {path: Document(path) for path in sorted(ROOT.glob("*.html"))}
    errors = []
    for path, doc in docs.items():
        if len(doc.ids) != len(set(doc.ids)):
            errors.append(f"{path.name}: duplicate HTML id")
        for ref in doc.references:
            target = urlsplit(urljoin(f"{BASE}/{path.stem}", ref))
            if target.netloc != HOST or target.scheme not in {"http", "https"}:
                continue
            file = route(unquote(target.path))
            if not file.is_file():
                errors.append(f"{path.name}: missing local file for {ref}")
            elif target.fragment and file in docs and unquote(target.fragment) not in docs[file].ids:
                errors.append(f"{path.name}: missing section for {ref}")

    locs = ET.parse(ROOT / "sitemap.xml").findall(".//{*}loc")
    sitemap_paths = set()
    for loc in locs:
        value = loc.text or ""
        url = urlsplit(value)
        if url.scheme != "https" or url.netloc != HOST or route(unquote(url.path)) not in docs:
            errors.append(f"sitemap.xml: invalid public route {value}")
        sitemap_paths.add(route(unquote(url.path)))
    for path in docs:
        if path.name != "404.html" and path not in sitemap_paths:
            errors.append(f"sitemap.xml: missing {path.name}")

    if not (ROOT / "alex-traynham-resume.pdf").read_bytes().startswith(b"%PDF-"):
        errors.append("The résumé is not a PDF")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {len(docs)} HTML files, {len(locs)} sitemap URLs, local links, and the résumé path.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
