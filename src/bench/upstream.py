"""The upstream issues filed about what the benchmarks found, and their kits.

    upstream/filed.yaml             every filed issue (or comment, or an existing issue
                                    linked instead of a duplicate): its URL, repo, date,
                                    title, the engine it is about, the ledger rows it
                                    covers (``covers``, matched as attributions.yaml's
                                    ``issues`` are) and their ids (``rows``)
    upstream/groups.yaml            the ledger's failures grouped by root cause, each
                                    with its target repo and triage
    upstream/<engine>/<slug>/       a kit: ISSUE.md, a repro, requirements, status.json

``bench publish --index`` reads filed.yaml through ``attribution.load``, so a filed
issue is linked from every ledger row it covers (published/reference-failures.md) and
from the snapshots' rows. ``tools/upstream_kits.py`` writes it (``record``).

The files are a subset of YAML that this module reads without PyYAML too: block
mappings and lists, full-line comments, and scalars written as JSON literals (strings
always double-quoted, ``[...]`` lists of them). ``tools/upstream_kits.py`` runs on a
laptop with nothing but Python; PyYAML, where installed, reads the same files the same
way (tests/test_upstream.py checks the committed ones).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

DIR = "upstream"
FILED = "filed.yaml"
GROUPS = "groups.yaml"
SCHEMA = 1
# What a ledger row is about where an issue covers it: the fields of a ``covers``.
COVER_KEYS = ("suites", "problems", "settings", "versions", "error")
TRIAGE = ("bug", "performance", "expected-behavior", "ours", "fixed-in-current",
          "needs-check")
# The classes that get an issue, and so a kit.
FILE_CLASSES = ("bug", "performance")
_ISSUE_URL = re.compile(r"^https://github\.com/(?P<repo>[^/\s]+/[^/\s]+)/(?:issues|pull)/"
                        r"(?P<number>\d+)(?:#issuecomment-\d+)?$")
# Projects that track bugs outside GitHub: the tracker's host, as a kit's ``repo``, and
# the page that files a bug there (a person files it; nothing here can).
TRACKERS = {
    "tracker.copasi.org": {"name": "COPASI's Bugzilla",
                           "new": "https://tracker.copasi.org/enter_bug.cgi?product=COPASI"},
}
_TRACKER_URL = re.compile(r"^https://(?P<host>[^/\s]+)/show_bug\.cgi\?id=(?P<number>\d+)$")


class UpstreamError(ValueError):
    """An upstream/ file is not as documented; the message says where."""


# --------------------------------------------------------------------------- #
# The YAML subset
# --------------------------------------------------------------------------- #
def _lines(text: str, where: str) -> list[tuple[int, int, str]]:
    out = []
    for n, raw in enumerate(text.splitlines(), 1):
        s = raw.rstrip()
        if not s.strip() or s.lstrip().startswith("#"):
            continue
        if "\t" in s[: len(s) - len(s.lstrip())]:
            raise UpstreamError(f"{where}:{n}: indent with spaces, not tabs")
        out.append((n, len(s) - len(s.lstrip()), s.strip()))
    return out


def _scalar(text: str, where: str, n: int) -> Any:
    try:
        return json.loads(text)
    except ValueError:
        raise UpstreamError(f"{where}:{n}: {text!r} is not a JSON literal (quote strings "
                            "with double quotes)") from None


def _split_key(item: str, where: str, n: int) -> tuple[str, str]:
    m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):(?:\s+(.*))?$", item)
    if not m:
        raise UpstreamError(f"{where}:{n}: expected `key: value`, not {item!r}")
    return m.group(1), (m.group(2) or "").strip()


def _block(lines: list, i: int, indent: int, where: str) -> tuple[Any, int]:
    """The block at ``lines[i]`` (at ``indent``): a list or a mapping."""
    if lines[i][2].startswith("- ") or lines[i][2] == "-":
        out: list[Any] = []
        while i < len(lines) and lines[i][1] == indent and lines[i][2].startswith("-"):
            n, _, s = lines[i]
            rest = s[1:].strip()
            if not rest:
                raise UpstreamError(f"{where}:{n}: write a list item on its own line")
            if re.match(r"^[A-Za-z_][A-Za-z0-9_]*:(\s|$)", rest):
                # A mapping item: its first key is on the dash's line.
                sub = [(n, indent + 2, rest)]
                j = i + 1
                while j < len(lines) and lines[j][1] > indent:
                    sub.append(lines[j])
                    j += 1
                value, k = _block(sub, 0, indent + 2, where)
                if k != len(sub):
                    raise UpstreamError(f"{where}:{sub[k][0]}: unexpected indent")
                out.append(value)
                i = j
            else:
                out.append(_scalar(rest, where, n))
                i += 1
        return out, i
    mapping: dict[str, Any] = {}
    while i < len(lines) and lines[i][1] == indent:
        n, _, s = lines[i]
        if s.startswith("-"):
            raise UpstreamError(f"{where}:{n}: a list item where a key was expected")
        key, value = _split_key(s, where, n)
        if key in mapping:
            raise UpstreamError(f"{where}:{n}: `{key}` given twice")
        i += 1
        if value:
            mapping[key] = _scalar(value, where, n)
        elif i < len(lines) and lines[i][1] > indent:
            mapping[key], i = _block(lines, i, lines[i][1], where)
        elif i < len(lines) and lines[i][1] == indent and lines[i][2].startswith("-"):
            mapping[key], i = _block(lines, i, indent, where)
        else:
            mapping[key] = None
    if i < len(lines) and lines[i][1] > indent:
        raise UpstreamError(f"{where}:{lines[i][0]}: unexpected indent")
    return mapping, i


def parse_text(text: str, where: str = "") -> Any:
    """The data in ``text``, a file in this module's YAML subset."""
    lines = _lines(text, where)
    if not lines:
        return None
    data, i = _block(lines, 0, lines[0][1], where)
    if i != len(lines):
        raise UpstreamError(f"{where}:{lines[i][0]}: unexpected indent")
    return data


def read(path: Path | str) -> Any:
    """A file in the subset, read with PyYAML where it is installed (the files are
    YAML), else with ``parse_text``."""
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    try:
        import yaml
    except ImportError:
        return parse_text(text, path.name)
    return yaml.safe_load(text)


def dump_value(value: Any, indent: int = 0) -> list[str]:
    """``value`` (a mapping, a list, or a scalar) as lines of the subset."""
    pad = " " * indent
    if isinstance(value, dict):
        out = []
        for k, v in value.items():
            if isinstance(v, (dict, list)) and v:
                if isinstance(v, list) and all(not isinstance(x, (dict, list)) for x in v):
                    out.append(f"{pad}{k}: {json.dumps(v, ensure_ascii=False)}")
                else:
                    out.append(f"{pad}{k}:")
                    out += dump_value(v, indent + 2)
            else:
                out.append(f"{pad}{k}: {json.dumps(v, ensure_ascii=False)}")
        return out
    if isinstance(value, list):
        out = []
        for v in value:
            if isinstance(v, dict) and v:
                sub = dump_value(v, indent + 2)
                out.append(f"{pad}- {sub[0].lstrip()}")
                out += sub[1:]
            else:
                out.append(f"{pad}- {json.dumps(v, ensure_ascii=False)}")
        return out
    return [pad + json.dumps(value, ensure_ascii=False)]


# --------------------------------------------------------------------------- #
# The registry of filed issues
# --------------------------------------------------------------------------- #
def repo_of(url: str) -> str | None:
    """``owner/name`` of a GitHub issue, pull request or issue-comment URL, or the host
    of a bug in one of the ``TRACKERS``."""
    m = _ISSUE_URL.match(url or "")
    if m:
        return m.group("repo")
    m = _TRACKER_URL.match(url or "")
    return m.group("host") if m and m.group("host") in TRACKERS else None


def filed_entries(data: Any, where: str = FILED) -> list[dict[str, Any]]:
    """The checked entries of a parsed filed.yaml."""
    if data is None:
        return []
    if not isinstance(data, dict) or data.get("schema", SCHEMA) != SCHEMA:
        raise UpstreamError(f"{where}: expected a mapping with schema {SCHEMA}")
    entries = data.get("filed") or []
    if not isinstance(entries, list):
        raise UpstreamError(f"{where}: `filed` must be a list")
    seen: set[str] = set()
    for k, e in enumerate(entries):
        at = f"{where} filed[{k}]"
        if not isinstance(e, dict):
            raise UpstreamError(f"{at}: expected a mapping")
        url = e.get("url") or ""
        repo = repo_of(url)
        if repo is None:
            raise UpstreamError(f"{at}: `url` must be a GitHub issue or comment URL, or a "
                                f"bug in {sorted(TRACKERS)}, not {url!r}")
        if e.get("repo") and e["repo"] != repo:
            raise UpstreamError(f"{at}: `repo` {e['repo']!r} is not the URL's ({repo})")
        if url in seen:
            raise UpstreamError(f"{at}: {url} is recorded twice")
        seen.add(url)
        covers = e.get("covers")
        if covers is not None:
            if not isinstance(covers, dict) or set(covers) - set(COVER_KEYS):
                raise UpstreamError(f"{at}: `covers` takes only {COVER_KEYS}")
            if not e.get("about"):
                raise UpstreamError(f"{at}: a covering entry names the engine it is `about`")
    return entries


def load_filed(root: Path | str) -> list[dict[str, Any]]:
    """The filed issues recorded under the repo ``root`` (none without the file)."""
    path = Path(root) / DIR / FILED
    if not path.exists():
        return []
    return filed_entries(read(path), str(Path(DIR) / FILED))
