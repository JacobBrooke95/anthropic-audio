"""Find candidate post URLs: sitemaps (authoritative) + listing pages (fast path)."""
from __future__ import annotations
import re
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from .config import SOURCES
from .util import http_get, log


def _clean(url: str) -> str:
    p = urlparse(url)
    return f"{p.scheme}://{p.netloc}{p.path.rstrip('/')}"


def _prefixes(src: dict) -> list[str]:
    return [src["prefix"], *src.get("extra_prefixes", [])]


_INDEX_PAGES = {p.rstrip("/") for s in SOURCES.values() for p in _prefixes(s)}


def _is_post(url: str, prefix: str) -> bool:
    if not url.startswith(prefix) or url in _INDEX_PAGES:      # e.g. /research/working-papers is an index
        return False
    rest = url[len(prefix):]
    return bool(rest) and "/" not in rest and "?" not in rest and "#" not in rest and not rest.startswith("page")


def _is_post_of(url: str, src: dict) -> bool:
    return any(_is_post(url, p) for p in _prefixes(src))


def aliases(url: str) -> list[str]:
    """The URL plus the same post under any legacy prefix of its source (e.g. claude.com/blog/x
    for claude.com/resources/articles/x), so a moved post is not mistaken for a new one."""
    out = [url]
    for src in SOURCES.values():
        prefixes = [src["prefix"], *src.get("legacy_prefixes", [])]
        for p in prefixes:
            if url.startswith(p):
                rest = url[len(p):]
                out += [q + rest for q in prefixes if q != p]
    return out


def _root_posts(html: str, root: str) -> set[str]:
    """Article slugs the listing links at the site root (href="/<slug>"), confirmed as articles
    by the page's RSC payload (a slug object near a publishedOn field)."""
    text = html.replace('\\"', '"')
    hrefs = set(re.findall(r'href="/([a-z0-9][a-z0-9-]*)"', text))
    out = set()
    for m in re.finditer(r'"slug":\{"_type":"slug","current":"([a-z0-9][a-z0-9-]*)"\}', text):
        if m.group(1) in hrefs and '"publishedOn"' in text[max(0, m.start() - 1500):m.end() + 1500]:
            out.add(root + m.group(1))
    return out


def discover() -> dict[str, dict]:
    """Return {url: {"source": key, "lastmod": iso|None, "via": "sitemap"|"listing"}}."""
    found: dict[str, dict] = {}
    sitemap_cache: dict[str, str] = {}
    for key, src in SOURCES.items():
        # --- sitemap
        try:
            xml = sitemap_cache.get(src["sitemap"]) or http_get(src["sitemap"])
            sitemap_cache[src["sitemap"]] = xml
            for m in re.finditer(r"<url>(.*?)</url>", xml, re.S):
                block = m.group(1)
                loc = re.search(r"<loc>\s*([^<\s]+)\s*</loc>", block)
                if not loc:
                    continue
                url = _clean(loc.group(1))
                if _is_post_of(url, src):
                    lm = re.search(r"<lastmod>\s*([^<\s]+)\s*</lastmod>", block)
                    found.setdefault(url, {"source": key, "lastmod": lm.group(1) if lm else None, "via": "sitemap"})
        except Exception as e:  # sitemap outage must not stop listing crawl
            log.warning("sitemap %s failed: %s", src["sitemap"], e)
        # --- listing page
        try:
            html = http_get(src["listing"])
            soup = BeautifulSoup(html, "lxml")
            for a in soup.find_all("a", href=True):
                url = _clean(urljoin(src["listing"], a["href"]))
                if _is_post_of(url, src):
                    found.setdefault(url, {"source": key, "lastmod": None, "via": "listing"})
            if src.get("root_posts"):
                for url in _root_posts(html, src["root_posts"]):
                    found.setdefault(url, {"source": key, "lastmod": None, "via": "listing-root"})
        except Exception as e:
            log.warning("listing %s failed: %s", src["listing"], e)
        for listing in src.get("extra_listings", []):
            try:
                for a in BeautifulSoup(http_get(listing), "lxml").find_all("a", href=True):
                    url = _clean(urljoin(listing, a["href"]))
                    if _is_post_of(url, src):
                        found.setdefault(url, {"source": key, "lastmod": None, "via": "listing"})
            except Exception as e:
                log.warning("listing %s failed: %s", listing, e)
    log.info("discover: %d candidate urls", len(found))
    return found
