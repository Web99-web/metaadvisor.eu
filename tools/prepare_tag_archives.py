"""Check/generate only approved A term controls; never edit article front matter."""
import argparse
import json
import tomllib
import re
from urllib.parse import unquote, urlsplit
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Hugo 0.128 retains these characters in .Path while removing them from its public URL.
RESERVED_TERM_KEYS = {
    "16b-liquidations": "$16b-liquidations",
    "banca-ditalia": "banca-d’italia",
    "betriebseffizienz": "betriebs\u00adeffizienz",
    "dun--bradstreet": "dun-&-bradstreet",
    "ma": "m&a",
    "michael-oleary": "michael-o'leary",
    "toms-hardware": "tom's-hardware",
    "trump-memecoin": "$trump-memecoin",
}

def expected_controls():
    policy = json.loads((ROOT / 'data/tag_policy.json').read_text(encoding='utf8'))
    expected = {}
    for lang, terms in policy['archives'].items():
        for slug, entry in terms.items():
            if any(p in ('', '.', '..') for p in slug.split('/')) or slug.startswith('.'):
                raise ValueError(f'Unsupported approved term path: {lang}/{slug}')
            rel = Path(lang) / 'tags' / slug / '_index.md'
            # Byte format matches the controls used by the benchmark.
            expected[rel] = '---\ntitle: '+json.dumps(entry['title'],ensure_ascii=False)+'\n_build:\n  render: always\n  list: always\n---\n'
    return expected

def protected_tag_cascades():
    """Reserve existing compatibility, redirect and retired paths before Hugo renders."""
    def read(path):
        return json.loads((ROOT / path).read_text(encoding="utf8"))
    routes = [x["url"] for x in read("migration/tag-compatibility.json")]
    routes += [x["url"] for x in read("migration/legacy-route-plan.json")]
    routes += [x["source"] for x in read("migration/http-redirects.json")]
    routes += list(read("migration/approved-route-resolutions.json")["resolutions"])
    terms = {lang: set() for lang in ("en", "de", "hr")}
    for url in routes:
        match = re.fullmatch(r"/(?:(de|hr)/)?tags/(.+?)/?", unquote(urlsplit(url).path))
        if match:
            lang, slug = match.groups()
            slug = re.sub(r"/(?:page/[1-9][0-9]*|index\.(?:html|xml))$", "", slug)
            if re.search(r"[\[\]{}*,?\\\s]", slug):
                raise ValueError(f"Reserved tag requires explicit glob escaping: {url}")
            # Hugo can preserve slashes in taxonomy labels (for example AML/CFT).
            terms[lang or "en"].update(
                "/tags/" + path.lower() for path in (slug, slug.split("/", 1)[0])
            )
    policy = read("data/tag_policy.json")
    for lang, aliases in policy["aliases"].items():
        for slug in aliases:
            if not re.search(r"[\[\]{}*,?\\/\s]", slug):
                terms[lang].add("/tags/" + slug.lower())
    for paths in terms.values():
        paths.update(
            "/tags/" + key for slug, key in RESERVED_TERM_KEYS.items()
            if "/tags/" + slug in paths
        )
    return [
        {"_build": {"render": "never", "list": "never"},
         "_target": {"kind": "term", "lang": lang, "path": "{" + ",".join(sorted(paths)) + "}"}}
        for lang, paths in terms.items()
    ]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--check', action='store_true'); args = ap.parse_args()
    config = tomllib.loads((ROOT/'config.toml').read_text(encoding='utf8'))
    if config.get('baseURL') != 'https://metaadvisor.eu/' or config.get('paginate') != 96:
        raise SystemExit('Unexpected root config scope or production URL/pagination; inspect TOML table placement')
    if config.get('cascade') != protected_tag_cascades():
        raise SystemExit('Reserved tag routes disagree with the migration inventories')
    base = ROOT / 'generated/topic-content'; expected = expected_controls()
    actual = {p.relative_to(base) for p in base.rglob('_index.md')}
    extras = actual - expected.keys()
    if extras:
        raise SystemExit(f'Unexpected controls need review, not automatic deletion: {sorted(map(str, extras))[:10]}')
    for rel, text in expected.items():
        p = base / rel
        if args.check:
            # Parse-free verification tolerates the original equivalent YAML spacing.
            s = p.read_text(encoding='utf8') if p.exists() else ''
            if s != text:
                raise SystemExit(f'Missing or unsafe A control: {p}')
        elif not p.exists():
            p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding='utf8')
    print(f'Approved A controls verified: {len(expected)}; source articles untouched')

if __name__ == '__main__': main()
