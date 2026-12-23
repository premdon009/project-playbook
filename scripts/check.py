#!/usr/bin/env python3
"""Check the playbook: item format, unique ids, stack entries, index and links.

    python3 scripts/check.py            # everything that needs no network
    python3 scripts/check.py --links    # also open every external link

Exit code 0 means no errors. A warning is something that could not be checked or
that needs a look; it is printed and counted, and never reported as a pass.
Only the standard library is used, so there is nothing to install.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PRIORITIES = {"must", "should", "later"}
PROJECT_TYPES = {"all", "cli", "data", "web", "api", "ai", "mobile", "desktop", "library"}
INDEXED_FOLDERS = ("checklists", "stacks", "howto", "templates")
STACK_FIELDS = ("Default", "Alternatives", "Don't use the default when", "Licence", "Checked")
STACK_MAX_AGE_DAYS = 180
FIELD_EXPERIENCE = "field experience"
LINK_WORKERS = 24
LINK_ATTEMPTS = 2
LINK_TIMEOUT_SECONDS = 15

ITEM_START = re.compile(r"^- \[")
ITEM = re.compile(r"^- \[ \] \*\*(?P<id>[A-Z]+-\d{2})\*\* · (?P<pri>[^·]+) · (?P<types>[^·]+) · (?P<text>.+)$")
ITEM_ID = re.compile(r"\b([A-Z]{2,8})-(\d{2})\b")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
CODE_FENCE = re.compile(r"^\s*(```|~~~)")


class Report:
    """Collects errors and warnings, each with the place it was found."""

    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"{where}: {message}")

    def warn(self, where: str, message: str) -> None:
        self.warnings.append(f"{where}: {message}")


def read_lines(path: Path) -> list[str]:
    """Return the file's lines with fenced code blanked, so examples are not checked."""
    lines, fenced = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        if CODE_FENCE.match(line):
            fenced = not fenced
            lines.append("")
        else:
            lines.append("" if fenced else line)
    return lines


def slug(heading: str) -> str:
    """Return the anchor GitHub makes for a heading."""
    text = LINK.sub(r"\1", heading).replace("`", "").lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def check_items(root: Path, report: Report) -> set[str]:
    """Check every checklist item and return the ids found."""
    seen: dict[str, str] = {}
    prefixes: dict[str, str] = {}
    for path in sorted((root / "checklists").glob("*.md")):
        name = path.relative_to(root).as_posix()
        lines = read_lines(path)
        count = 0
        for number, line in enumerate(lines, 1):
            if not ITEM_START.match(line):
                continue
            count += 1
            where = f"{name}:{number}"
            match = ITEM.match(line)
            if not match:
                report.error(where, "item is not '- [ ] **ID-00** · priority · types · text'")
                continue
            item_id = match["id"]
            if item_id in seen:
                report.error(where, f"duplicate id {item_id}, first used at {seen[item_id]}")
            seen.setdefault(item_id, where)
            prefix = item_id.split("-")[0]
            if prefixes.setdefault(prefix, name) != name:
                report.error(where, f"prefix {prefix} already belongs to {prefixes[prefix]}")
            check_item_labels(match, where, report)
            check_item_details(lines[number : number + 2], where, item_id, report)
        if not count:
            report.error(name, "checklist has no items")
        if len({p for p, owner in prefixes.items() if owner == name}) > 1:
            report.error(name, "checklist uses more than one id prefix")
    return set(seen)


def check_item_labels(match: re.Match[str], where: str, report: Report) -> None:
    """The priority and the project types come from the fixed lists."""
    if match["pri"] not in PRIORITIES:
        report.error(where, f"{match['id']} has unknown priority '{match['pri']}'")
    types = {part.strip() for part in match["types"].split(",")}
    if types - PROJECT_TYPES:
        report.error(where, f"{match['id']} has unknown project type {sorted(types - PROJECT_TYPES)}")
    if "all" in types and len(types) > 1:
        report.error(where, f"{match['id']} mixes 'all' with other project types")


def check_item_details(details: list[str], where: str, item_id: str, report: Report) -> None:
    """An item is followed by its Why line and then its Source line."""
    why = details[0] if details else ""
    source = details[1] if len(details) > 1 else ""
    if not re.match(r"^  - Why: \S", why):
        report.error(where, f"{item_id} has no '  - Why: …' line under it")
    match = re.match(r"^  - Source: (.+)$", source)
    if not match:
        report.error(where, f"{item_id} has no '  - Source: …' line")
    elif match[1] != FIELD_EXPERIENCE and not LINK.search(match[1]):
        report.error(where, f"{item_id} source is neither a link nor '{FIELD_EXPERIENCE}'")


def check_mentions(root: Path, ids: set[str], report: Report) -> None:
    """An item id mentioned anywhere must exist."""
    prefixes = {item_id.split("-")[0] for item_id in ids}
    for path in markdown_files(root):
        for number, line in enumerate(read_lines(path), 1):
            for match in ITEM_ID.finditer(line):
                if match[1] in prefixes and match[0] not in ids:
                    where = f"{path.relative_to(root).as_posix()}:{number}"
                    report.error(where, f"mentions {match[0]}, which does not exist")


def check_stacks(root: Path, report: Report, today: dt.date) -> None:
    """Every layer in stacks/ has all five fields, and a licence for each tool it links."""
    for path in sorted((root / "stacks").glob("*.md")):
        name = path.relative_to(root).as_posix()
        layers: list[tuple[str, int, dict[str, str]]] = []
        for number, line in enumerate(read_lines(path), 1):
            heading = HEADING.match(line)
            if heading and len(heading[1]) == 3:
                layers.append((heading[2], number, {}))
            field = re.match(r"^- \*\*(.+?):\*\* (.+)$", line)
            if field and layers:
                layers[-1][2][field[1]] = field[2]
        if not layers:
            report.error(name, "stack file has no '### layer' headings")
        for layer, number, fields in layers:
            where = f"{name}:{number}"
            check_layer(layer, fields, where, report)
            check_date(fields.get("Checked", ""), where, layer, report, today)


def check_layer(layer: str, fields: dict[str, str], where: str, report: Report) -> None:
    for wanted in STACK_FIELDS:
        if wanted not in fields:
            report.error(where, f"layer '{layer}' has no '{wanted}' field")
    for wanted in ("Default", "Alternatives"):
        for tool, target in LINK.findall(fields.get(wanted, "")):
            if target.startswith("https://") and tool not in fields.get("Licence", ""):
                report.error(where, f"layer '{layer}' gives no licence for {tool}")


def check_date(text: str, where: str, layer: str, report: Report, today: dt.date) -> None:
    if not text:
        return
    try:
        checked = dt.date.fromisoformat(text)
    except ValueError:
        report.error(where, f"layer '{layer}' has a Checked date that is not YYYY-MM-DD: '{text}'")
        return
    # One day of slack: the author's time zone may be ahead of the CI machine's.
    if checked > today + dt.timedelta(days=1):
        report.error(where, f"layer '{layer}' was checked in the future: {text}")
    elif (today - checked).days > STACK_MAX_AGE_DAYS:
        report.warn(where, f"layer '{layer}' was last checked on {text}; check it again")


def check_index(root: Path, report: Report) -> None:
    """README.md links every file in the four content folders."""
    readme = root / "README.md"
    if not readme.is_file():
        report.error("README.md", "missing")
        return
    linked = {target.split("#")[0] for line in read_lines(readme) for _, target in LINK.findall(line)}
    for folder in INDEXED_FOLDERS:
        for path in sorted((root / folder).glob("*")):
            relative = path.relative_to(root).as_posix()
            if path.is_file() and relative not in linked:
                report.error("README.md", f"index does not list {relative}")


def markdown_files(root: Path) -> list[Path]:
    """Every Markdown file except the templates, whose links point into other repos."""
    files = sorted(root.glob("*.md"))
    for folder in ("checklists", "stacks", "howto"):
        files += sorted((root / folder).glob("*.md"))
    return files


def collect_links(root: Path, report: Report) -> dict[str, str]:
    """Check relative links now; return external ones as url -> first place used."""
    external: dict[str, str] = {}
    for path in markdown_files(root):
        name = path.relative_to(root).as_posix()
        for number, line in enumerate(read_lines(path), 1):
            for _, target in LINK.findall(line):
                where = f"{name}:{number}"
                if target.startswith("https://"):
                    external.setdefault(target, where)
                elif target.startswith("http://"):
                    report.error(where, f"use https: {target}")
                else:
                    check_relative(path, target, where, report)
    return external


def check_relative(path: Path, target: str, where: str, report: Report) -> None:
    file_part, _, anchor = target.partition("#")
    destination = (path.parent / urllib.parse.unquote(file_part)).resolve() if file_part else path
    if not destination.exists():
        report.error(where, f"broken link to {target}")
    elif anchor and destination.suffix == ".md":
        headings = (HEADING.match(line) for line in read_lines(destination))
        if anchor not in {slug(match[2]) for match in headings if match}:
            report.error(where, f"no heading for the anchor in {target}")


def open_link(url: str) -> tuple[str, str]:
    """Return (level, message): '' is fine, 'error' is broken, 'warn' could not be checked."""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; link-check)"})
    message = ""
    for attempt in range(LINK_ATTEMPTS):
        if attempt:
            time.sleep(2 * attempt)
        try:
            with urllib.request.urlopen(request, timeout=LINK_TIMEOUT_SECONDS) as response:
                before = urllib.parse.urlsplit(url).hostname
                after = urllib.parse.urlsplit(response.url).hostname
                if before != after:
                    return "warn", f"redirects to another site: {url} -> {response.url}"
                return "", ""
        except urllib.error.HTTPError as error:
            if error.code in (404, 410):
                return "error", f"{url} returned {error.code}"
            message = f"{url} returned {error.code}"
        except OSError as error:
            message = f"{url} failed: {getattr(error, 'reason', error)}"
            if "Name or service not known" in message:
                return "error", message
    return "warn", f"could not check {message}"


def check_external(links: dict[str, str], report: Report) -> None:
    with ThreadPoolExecutor(max_workers=LINK_WORKERS) as pool:
        for (_, where), (level, message) in zip(links.items(), pool.map(open_link, links), strict=True):
            if level == "error":
                report.error(where, message)
            elif level:
                report.warn(where, message)


def run(root: Path, *, links: bool = False, today: dt.date | None = None) -> Report:
    """Run every check on the playbook at `root`."""
    report = Report()
    ids = check_items(root, report)
    check_mentions(root, ids, report)
    check_stacks(root, report, today or dt.datetime.now(dt.UTC).date())
    check_index(root, report)
    external = collect_links(root, report)
    if links:
        check_external(external, report)
    print(f"{len(ids)} items, {len(external)} external links ({'opened' if links else 'not opened'})")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the playbook's items, index, stacks and links.")
    parser.add_argument("--links", action="store_true", help="also open every external link")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent, help="playbook folder")
    args = parser.parse_args()
    report = run(args.root, links=args.links)
    for line in report.warnings:
        print(f"warning  {line}")
    for line in report.errors:
        print(f"error    {line}")
    print(f"{len(report.errors)} errors, {len(report.warnings)} warnings")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
