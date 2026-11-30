from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET
import hashlib

root = Path("_site").resolve()
class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ("href", "src") or not value:
                continue
            url = urlsplit(value)
            assert url.scheme != "file", (self.file, value)
            if url.scheme or url.netloc or not url.path or url.path == "/":
                continue
            if url.path.startswith("/research/"):
                target = root / unquote(url.path[len("/research/"):])
            elif url.path.startswith("/"):
                raise AssertionError(f"Unexpected root-relative link: {value}")
            else:
                target = self.file.parent / unquote(url.path)
            if target.is_dir():
                target = target / "index.html"
            assert target.is_file() and target.resolve().is_relative_to(root), (self.file, value)

assert (root / "index.html").is_file()
assert (root / "about/index.html").is_file()
assert (root / "archive/index.html").is_file()
assert 'class="masthead"' in (root / "index.html").read_text()
assert 'class="subscribe"' in (root / "index.html").read_text()
ET.parse(root / "feed.xml")
css = root / "assets/site.css"
assert css.is_file()
version = hashlib.sha256(css.read_bytes()).hexdigest()
assert css.read_bytes() == Path("assets/site.css").read_bytes()
for file in root.rglob("*.html"):
    assert f'href="/research/assets/site.css?v={version}"' in file.read_text(), file
    parser = Links()
    parser.file = file
    parser.feed(file.read_text())
    assert "AI-generated" in file.read_text(), file
print("Site validation passed")

# Every published content page must appear in the static search index.
search = root / "search/index.html"
assert search.is_file()
class SearchEntries(HTMLParser):
    def __init__(self):
        super().__init__()
        self.routes = set()
        self.kind = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "li":
            self.kind = attrs.get("data-kind")
        if tag == "a" and self.kind:
            self.routes.add((self.kind, attrs["href"]))
    def handle_endtag(self, tag):
        if tag == "li":
            self.kind = None
parser = SearchEntries()
parser.feed(search.read_text())
expected = set()
for kind, directory in (("paper", "papers"), ("concept", "concepts"), ("topic", "topics")):
    assert (root / directory / "index.html").is_file()
    for page in (root / directory).glob("*/index.html"):
        expected.add((kind, "/research/" + page.parent.relative_to(root).as_posix() + "/"))
for page in root.glob("[0-9][0-9][0-9][0-9]/*/*/index.html"):
    expected.add(("issue", "/research/" + page.parent.relative_to(root).as_posix() + "/"))
assert parser.routes == expected, (parser.routes - expected, expected - parser.routes)
assert len([x for x in expected if x[0] == "topic"]) == 4
assert (root / "assets/search.js").is_file()
print("Topic and search index validation passed")
