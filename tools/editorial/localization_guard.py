"""Verify the localized metadata of article groups touched by a publication."""
import hashlib
import json
from pathlib import PurePosixPath
import re

from indexnow import ARTICLE, scalar


def read_metadata(path):
    text = path.read_text(encoding="utf-8-sig")
    m = re.match(r"\A---\r?\n(.*?)\r?\n---[ \t]*(?=\r?\n|$)", text, re.S)
    if not m:
        raise ValueError(f"Missing article front matter: {path}")
    fields = m[1]
    values = {}
    for key in ("title", "slug", "translationKey", "url", "draft",
                "localization_review_sha256", "localization_exception_reason",
                "localization_exception_approval"):
        if len(re.findall(r"^" + re.escape(key) + ":", fields, re.M)) > 1:
            raise ValueError(f"Duplicate {key}: {path}")
        values[key] = scalar(fields, key)
    return values


def review_digest(language, metadata):
    """Bind the review stamp to the exact approved localized fields."""
    fields = [language, *(metadata.get(key) for key in
                         ("translationKey", "title", "slug", "localization_exception_reason",
                          "localization_exception_approval"))]
    return hashlib.sha256(json.dumps(fields, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def check_localizations(root, changes):
    touched = [row for row in changes if row["status"][0] in ("A", "M", "R")
               and ARTICLE.fullmatch(row["path"]) and PurePosixPath(row["path"]).name != "_index.md"]
    if not touched:
        return []
    deleted = {row["path"] for row in changes if row["status"] == "D"}
    migration_path = root / "migration/article-slug-redirects.json"
    migration = json.loads(migration_path.read_text(encoding="utf-8")) if migration_path.is_file() else []
    historical = {route["historical"]["new_path"]: route for route in migration if "historical" in route}
    historical_keys = set()
    migration_paths = {}
    checked = {}
    dates = set()
    for row in touched:
        rel = row["path"]
        m = re.fullmatch(r"content/(?:(hr|de)/)?news/(\d{4}/\d{2}/\d{2})/[^/]+\.md", rel)
        if not m:
            raise ValueError(f"Publication requires a dated article path: {rel}")
        meta = read_metadata(root / rel)
        if meta["draft"] is True:
            continue
        if not meta["translationKey"]:
            raise ValueError(f"Missing translationKey: {rel}")
        if rel in historical and historical[rel]["historical"]["old_path"] in deleted:
            route = historical[rel]
            record = route["historical"]
            language = m[1]
            slug = meta["slug"]
            if (language not in ("hr", "de") or route["status"] != 301
                or not route["source"].startswith(f"https://metaadvisor.eu/{language}/news/")
                or not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug)
                or not rel.endswith(f"/{slug}.md")
                or (root / record["old_path"]).exists()
                or meta["translationKey"] != record["translation_key"]
                or route["target"] != f"https://metaadvisor.eu/{language}/news/{slug}/"
                or meta["url"] not in (None, f"/{language}/news/{slug}/")):
                raise ValueError(f"Historical slug migration disagrees with approved route: {rel}")
            historical_keys.add(meta["translationKey"])
            continue
        checked[rel] = meta
        dates.add(m[2])
        for route in migration:
            if route["status"] != 301:
                continue
            new_slug = route["target"].rstrip("/").rsplit("/", 1)[-1]
            old_slug = route["source"].rstrip("/").rsplit("/", 1)[-1]
            lang = m[1] or "en"
            url = "https://metaadvisor.eu" + ("" if lang == "en" else "/" + lang) + "/news/" + new_slug + "/"
            if url == route["target"] and rel.endswith("/" + new_slug + ".md"):
                old_rel = str(PurePosixPath(rel).with_name(old_slug + ".md"))
                if old_rel in deleted:
                    migration_paths[rel] = meta["translationKey"]
    keys = {meta["translationKey"] for meta in checked.values()}
    groups = {key: {} for key in keys}
    for day in sorted(dates):
        for lang in ("hr", "de", "en"):
            top = "content/news" if lang == "en" else f"content/{lang}/news"
            for path in sorted((root / top / day).glob("*.md")):
                if path.name == "_index.md":
                    continue
                rel = path.relative_to(root).as_posix()
                meta = checked.get(rel)
                if meta is None:
                    # Look up the key before parsing unrelated historical front matter.
                    text = path.read_text(encoding="utf-8-sig")
                    header = re.match(r"\A---\r?\n(.*?)\r?\n---[ \t]*(?=\r?\n|$)", text, re.S)
                    if not header:
                        continue
                    if scalar(header[1], "translationKey") not in keys:
                        continue
                    meta = read_metadata(path)
                key = meta["translationKey"]
                if key not in keys or meta["draft"] is True:
                    continue
                if lang in groups[key]:
                    raise ValueError(f"More than one {lang} article for translationKey {key}")
                groups[key][lang] = (rel, meta)
    for key, group in groups.items():
        if set(group) != {"hr", "de", "en"}:
            raise ValueError(f"Expected HR, DE and EN with the same translationKey: {key}")
        english = group["en"][1]
        for lang, (rel, meta) in group.items():
            if not isinstance(meta["title"], str) or not meta["title"].strip():
                raise ValueError(f"Missing localized title: {rel}")
            if not isinstance(meta["slug"], str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", meta["slug"]):
                raise ValueError(f"Invalid localized slug: {rel}")
            prefix = "" if lang == "en" else "/" + lang
            if meta["url"] not in (None, prefix + "/news/" + meta["slug"] + "/"):
                raise ValueError(f"URL override disagrees with localized slug: {rel}")
            if lang != "en" and meta["title"].strip().casefold() == english["title"].strip().casefold():
                raise ValueError(f"{lang.upper()} title equals the EN title: {rel}")
            if lang != "en" and meta["slug"] == english["slug"]:
                reason = meta["localization_exception_reason"]
                approval = meta["localization_exception_approval"]
                if not isinstance(reason, str) or not reason.strip() or not isinstance(approval, str) or not approval.startswith("https://"):
                    raise ValueError(f"{lang.upper()} slug equals EN without documented approval: {rel}")
            # A migration is exempt from stamps only when both translated paths
            # match the approved redirect manifest and their old files are deleted.
            migrating = all(group[code][0] in migration_paths for code in ("hr", "de"))
            if not migrating and meta["localization_review_sha256"] != review_digest(lang, meta):
                raise ValueError(f"Missing or stale localized title/slug review: {rel}")
    return sorted(set(groups) | historical_keys)
