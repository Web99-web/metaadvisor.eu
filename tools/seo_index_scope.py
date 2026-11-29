"""Explicit auxiliary SEO scope shared by the release checks and finalizer."""
from itertools import chain
import json
from pathlib import Path
import re
from urllib.parse import unquote, urljoin

DOMAIN = "https://metaadvisor.eu"


def auxiliary_scope(root, output):
    """Return {language: {URL: output path}} and the permitted news pagers."""
    policy = Path(root) / "data/seo_index_scope.json"
    scope = {lang: {} for lang in ("en", "de", "hr")}
    pagers = set()
    # Historical outputs and fixtures without this policy use the article-only sitemap.
    if not policy.is_file():
        return scope, pagers
    from lxml import html

    excluded = set(json.loads(policy.read_text(encoding="utf-8"))["excluded_category_paths"])
    aliases = json.loads((Path(root) / "data/article_routes.json").read_text(encoding="utf-8"))["aliases"]
    aliases = {unquote(url) for url in aliases}
    tag_policy = Path(root) / "data/tag_policy.json"
    tag_aliases = json.loads(tag_policy.read_text(encoding="utf-8"))["aliases"] if tag_policy.is_file() else {}
    for lang, routes in scope.items():
        prefix = "" if lang == "en" else lang + "/"
        search = json.loads((output / prefix / "index.json").read_text(encoding="utf-8"))
        published = {unquote(DOMAIN + row["url"]) for row in search} - aliases
        paths = [prefix, prefix + "news/"]
        topic_aliases = {unquote(slug) for slug in tag_aliases.get(lang, {})}
        archives = (output / prefix / "categories").glob("*/index.html")
        topics = (output / prefix / "tags").glob("*/index.html")
        for archive in chain(archives, topics):
            if archive.parent.parent.name == "tags" and archive.parent.name in topic_aliases:
                continue
            term = archive.parent.relative_to(output).as_posix() + "/"
            if "/" + term in excluded:
                continue
            url = DOMAIN + "/" + term
            pages = [archive, *(archive.parent / "page").glob("*/index.html")]
            for page in pages:
                raw = page.read_bytes()
                if b"card-title" not in raw:
                    continue
                doc = html.fromstring(raw)
                cards = doc.xpath(
                    '//h3[contains(concat(" ", normalize-space(@class), " "), " card-title ")]/a/@href'
                )
                if any(unquote(urljoin(url, href)) in published for href in cards):
                    paths.append(term)
                    break
        routes.update((DOMAIN + "/" + path, path + "index.html") for path in paths)
        for page in (output / prefix / "news/page").glob("*/index.html"):
            number = page.parent.name
            if re.fullmatch(r"[1-9][0-9]*", number) and int(number) > 1:
                pagers.add(page.relative_to(output).as_posix())
    return scope, pagers
