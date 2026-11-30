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
