"""Validate exact article URL migrations without activating edge redirects."""
import json
from pathlib import Path
import re

from migration_gate import key, relative

ARTICLE = re.compile(r"https://metaadvisor\.eu/(hr|de)/news/[a-z0-9-]+/")


def slug_redirects(root, output=None):
    path = root / "migration/article-slug-redirects.json"
    if not path.is_file():
        return {}
    rows = json.loads(path.read_text(encoding="utf-8"))
    result = {}
    for row in rows:
        source, target = key(row["source"]), key(row["target"])
        old, new = ARTICLE.fullmatch(source), ARTICLE.fullmatch(target)
        if row["status"] != 301 or not old or not new or old[1] != new[1] or source in result:
            raise ValueError(f"Invalid one-step same-language slug redirect: {row}")
        result[source] = target
    targets = set(result.values())
    legacy = json.loads((root / "migration/http-redirects.json").read_text(encoding="utf-8"))
    aliases = json.loads((root / "data/article_routes.json").read_text(encoding="utf-8"))["aliases"]
    legacy_sources = {key(row["source"]) for row in legacy}
    legacy_targets = {}
    for row in legacy:
        legacy_targets.setdefault(key(row["target"]), []).append(row)
    alias_urls = {key(url) for url in (*aliases, *aliases.values())}
    successor_pairs = {
        key(row["target"]): key(row["historical"]["legacy_source"])
        for row in rows if "historical" in row
    }
    for target, predecessor in successor_pairs.items():
        matching = legacy_targets.get(target, [])
        if len(matching) != 1 or key(matching[0]["source"]) != predecessor or matching[0]["status"] != 301:
            raise ValueError(f"Historical predecessor must redirect straight to {target}")
    if (len(targets) != len(result) or targets & result.keys()
        or (targets | result.keys()) & (legacy_sources | alias_urls)
        or result.keys() & legacy_targets.keys()
        or (targets & legacy_targets.keys()) != successor_pairs.keys()):
        raise ValueError("Slug migration has duplicate destinations, chains or a reserved route collision")
    if output is not None:
        for source, target in result.items():
            if (output / relative(source)).exists():
                raise ValueError(f"Old slug must be handled by HTTP 301, not an origin HTML alias: {source}")
            if not (output / relative(target)).is_file():
                raise ValueError(f"New slug has no rendered destination: {target}")
    return result
