"""Check that internal links in the built site point to existing pages, files and anchors.

Usage: python scripts/check_links.py [build directory, default: public]
External links are not checked, so other sites being down cannot fail the build.
"""

import re
import sys
import tomllib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

REPOSITORY = Path(__file__).resolve().parent.parent
IMAGE_META = {"og:image", "twitter:image"}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.anchors = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.anchors.update(filter(None, (attrs.get("id"), attrs.get("name") if tag == "a" else None)))
        self.links += [attrs[key] for key in ("href", "src", "data-zoom-src") if attrs.get(key)]
        self.links += [part.split()[0] for part in (attrs.get("srcset") or "").split(", ") if part.strip()]
        if tag == "meta" and (attrs.get("property") or attrs.get("name")) in IMAGE_META:
            self.links.append(attrs.get("content") or "")


def find_problems(root, base_url):
    host = urlsplit(base_url).netloc
    pages, links = {}, []
    for path in sorted(root.rglob("*.html")):
        parser = PageParser()
        parser.feed(path.read_text(encoding="utf-8"))
        pages[path] = parser.anchors
        links += [(path, link) for link in parser.links]
    for path in sorted(root.rglob("*.css")):
        found = re.findall(r"url\(\s*['\"]?([^'\")]+)", path.read_text(encoding="utf-8"))
        links += [(path, link) for link in found]
    if not pages:
        sys.exit(f"No HTML pages found in {root}. Build the site first.")

    problems = set()
    for source, link in links:
        page_url = urljoin(base_url, source.relative_to(root).as_posix())
        url = urlsplit(urljoin(page_url, link.strip()))
        if url.scheme not in ("http", "https") or url.netloc != host:
            continue
        target = root / unquote(url.path).lstrip("/")
        if target.is_dir():
            target /= "index.html"
        name = source.relative_to(root).as_posix()
        if not target.is_file():
            problems.add(f"{name}: missing target {link}")
        elif url.fragment and target in pages and unquote(url.fragment) not in pages[target]:
            problems.add(f"{name}: missing anchor {link}")
    return len(pages), sorted(problems)


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "public").resolve()
    config = tomllib.loads((REPOSITORY / "config/_default/hugo.toml").read_text(encoding="utf-8"))
    page_count, problems = find_problems(root, config["baseURL"])
    for problem in problems:
        print(problem)
    print(f"Checked {page_count} pages, found {len(problems)} broken internal links.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
