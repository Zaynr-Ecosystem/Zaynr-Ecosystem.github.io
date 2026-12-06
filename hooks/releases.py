# Copyright (c) 2026 Zar - Zaynr-Ecosystem

import json
import logging
import os
import re
import urllib.error
import urllib.parse
import urllib.request

LOG = logging.getLogger("mkdocs.hooks.releases")
REPO = "Zaynr-Ecosystem/BlockProt-Reloaded"
RELEASES_URL = f"https://github.com/{REPO}/releases"
API_URL = f"https://api.github.com/repos/{REPO}/releases?per_page=100"
EDITIONS = {
    "main": ("BlockProt Reloaded", ""),
    "reloaded_legacy": ("BlockProt Reloaded Legacy", "bprl-"),
    "legacy": ("BlockProt Legacy", "bpl-"),
}
PLACEHOLDER = re.compile(r"\{\{\s*bpr\.(main|reloaded_legacy|legacy)\s*\}\}")
HISTORY = re.compile(r"<!--\s*release-history:(main|reloaded_legacy|legacy)\s*-->")
LABELS = {
    "en": {"published": "Published", "prerelease": "Pre-release", "notes": "Release notes",
           "none": "No release published yet.", "offline": "The release list could not be loaded during this build. See",
           "all": "All releases on GitHub"},
    "es": {"published": "Publicada", "prerelease": "Prelanzamiento", "notes": "Notas de la versión",
           "none": "Todavía no hay versiones publicadas.", "offline": "No se pudo cargar la lista de versiones en esta compilación. Consulta",
           "all": "Todas las versiones en GitHub"},
}

_releases = None


def _edition(tag):
    for key, (_, prefix) in EDITIONS.items():
        if prefix and tag.startswith(prefix):
            return key
    return "main"


def _fetch():
    request = urllib.request.Request(API_URL, headers={"Accept": "application/vnd.github+json", "User-Agent": "zaynr-docs-build"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
        LOG.info("Release fetch failed, rendering links only: %s", error)
        return None
    releases = {key: [] for key in EDITIONS}
    for item in data:
        if item.get("draft"):
            continue
        tag = item.get("tag_name") or ""
        releases[_edition(tag)].append({
            "tag": tag,
            "version": tag[len(EDITIONS[_edition(tag)][1]):] or tag,
            "name": item.get("name") or tag,
            "date": (item.get("published_at") or "")[:10],
            "prerelease": bool(item.get("prerelease")),
            "url": item.get("html_url") or RELEASES_URL,
            "body": item.get("body") or "",
        })
    return releases


def on_config(config, **kwargs):
    global _releases
    _releases = _fetch()
    return config


def _latest(edition):
    if not _releases or not _releases[edition]:
        return None
    stable = [r for r in _releases[edition] if not r["prerelease"]]
    return (stable or _releases[edition])[0]


def _demote(body):
    return re.sub(r"^(#{1,4})(\s)", lambda m: "#" * min(6, len(m.group(1)) + 2) + m.group(2), body, flags=re.M)


def _absolute_links(body, tag):
    base = f"https://github.com/{REPO}/blob/{tag}/docs/RELEASE_NOTES/"

    def fix(match):
        target = match.group(1)
        if re.match(r"^(https?:|mailto:|#)", target):
            return match.group(0)
        return f"]({urllib.parse.urljoin(base, target)})"

    return re.sub(r"\]\(([^)\s]+)\)", fix, body)


def _history(edition, labels):
    if _releases is None:
        return f'{labels["offline"]} [{labels["all"]}]({RELEASES_URL}).'
    items = _releases[edition]
    if not items:
        return labels["none"]
    blocks = []
    for index, release in enumerate(items):
        badge = f' <span class="release-badge">{labels["prerelease"]}</span>' if release["prerelease"] else ""
        opened = " open" if index == 0 else ""
        blocks.append(
            f'<div class="release-card" markdown>\n\n'
            f'<p class="release-head"><a href="{release["url"]}"><strong>{release["version"]}</strong></a>{badge}'
            f' <span class="release-date">{labels["published"]} {release["date"]}</span></p>\n\n'
            f'<details markdown{opened}>\n<summary>{labels["notes"]}</summary>\n\n'
            f'{_demote(_absolute_links(release["body"], release["tag"])).strip()}\n\n</details>\n\n</div>'
        )
    blocks.append(f'[{labels["all"]}]({RELEASES_URL})')
    return "\n\n".join(blocks)


def on_page_markdown(markdown, page, **kwargs):
    labels = LABELS["es"] if page.file.src_uri.endswith(".es.md") else LABELS["en"]

    def version(match):
        latest = _latest(match.group(1))
        return f"`{latest['version']}`" if latest else f"[GitHub Releases]({RELEASES_URL})"

    markdown = PLACEHOLDER.sub(version, markdown)
    return HISTORY.sub(lambda m: _history(m.group(1), labels), markdown)
