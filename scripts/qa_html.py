#!/usr/bin/env python3
"""Offline QA for HPTT standalone money-page drafts.

Usage:
    python3 scripts/qa_html.py [file-or-directory ...]

Exit code is non-zero when errors are found. Warnings require human review but
do not fail the run. This is intentionally dependency-free.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

INTERNAL_NOTE_PATTERNS = [
    r"TODO",
    r"FIXME",
    r"\[ LIVE WOOCOMMERCE",
    r"\[PLACEHOLDER",
    r"₹__",
    r"verify (?:this|the|before|price)",
    r"WooCommerce Hero Price Note",
    r"Pricing Table Check",
    r"Schema Note",
    r"Do NOT publish",
    r"must verify",
]


def unescape(text: str) -> str:
    return html.unescape(re.sub(r"\s+", " ", text)).strip()


def extract(pattern: str, source: str, flags: int = re.I | re.S) -> str:
    match = re.search(pattern, source, flags)
    return unescape(match.group(1)) if match else ""


def jsonld_blocks(source: str) -> list[dict]:
    blocks: list[dict] = []
    for raw in re.findall(
        r"<script[^>]+application/ld\+json[^>]*>(.*?)</script>", source, re.I | re.S
    ):
        try:
            blocks.append(json.loads(html.unescape(raw)))
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON-LD: {exc}") from exc
    return blocks


def schema_types(node) -> list[str]:
    found: list[str] = []
    if isinstance(node, dict):
        value = node.get("@type")
        if isinstance(value, str):
            found.append(value)
        elif isinstance(value, list):
            found.extend(str(item) for item in value)
        for child in node.values():
            found.extend(schema_types(child))
    elif isinstance(node, list):
        for child in node:
            found.extend(schema_types(child))
    return found


def audit(path: Path) -> tuple[list[str], list[str]]:
    source = path.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []
    warnings: list[str] = []

    title = extract(r"<title>(.*?)</title>", source)
    description = extract(r'<meta\s+name="description"\s+content="(.*?)"', source)
    h1s = [
        unescape(re.sub(r"<[^>]+>", "", item))
        for item in re.findall(r"<h1\b[^>]*>(.*?)</h1>", source, re.I | re.S)
    ]
    headings: list[tuple[int, str]] = []
    for level, body in re.findall(r"<h([1-6])\b[^>]*>(.*?)</h\1>", source, re.I | re.S):
        text = unescape(re.sub(r"<[^>]+>", " ", body))
        if text:
            headings.append((int(level), text))
    canonical = extract(r'<link\s+rel="canonical"\s+href="(.*?)"', source)

    if not title:
        errors.append("missing <title>")
    elif len(title) > 60:
        errors.append(f"title is {len(title)} chars (max 60)")
    if not description:
        errors.append("missing meta description")
    elif len(description) > 155:
        errors.append(f"meta description is {len(description)} chars (max 155)")
    if len(h1s) != 1:
        errors.append(f"expected one H1, found {len(h1s)}")
    if headings and headings[0][0] != 1:
        errors.append(f"first heading is H{headings[0][0]}, expected H1")
    previous_level = 0
    for level, text in headings:
        if previous_level and level > previous_level + 1:
            errors.append(f"heading level jumps from H{previous_level} to H{level}: {text[:70]}")
        if level == 6:
            warnings.append(f"H6 used for '{text[:60]}'; use a card/definition list instead")
        previous_level = level
    lowered = [text.lower() for _, text in headings]
    duplicates = sorted({text for text in lowered if lowered.count(text) > 1})
    if duplicates:
        warnings.append("duplicate heading text: " + "; ".join(duplicates[:3]))
    for index, (level, text) in enumerate(headings[:-1]):
        if re.search(r"other tours you may like", text, re.I):
            next_level, _ = headings[index + 1]
            if next_level == 2:
                errors.append("related-tour product titles are H2 under an H3 'Other Tours' heading")
    overviews = [text for _, text in headings if text.lower().startswith("tour overview")]
    if len(overviews) > 1:
        warnings.append("multiple 'Tour Overview' headings found")
    if not canonical:
        warnings.append("no explicit canonical link; WordPress/Rank Math must supply it")

    try:
        blocks = jsonld_blocks(source)
    except ValueError as exc:
        errors.append(str(exc))
        blocks = []
    if not blocks:
        errors.append("no JSON-LD found")

    types = [kind for block in blocks for kind in schema_types(block)]
    if "FAQPage" in types:
        schema_questions = []
        for block in blocks:
            stack = [block]
            while stack:
                node = stack.pop()
                if isinstance(node, dict):
                    if node.get("@type") == "FAQPage":
                        for question in node.get("mainEntity", []):
                            name = question.get("name")
                            if name:
                                schema_questions.append(unescape(name))
                    stack.extend(node.values())
                elif isinstance(node, list):
                    stack.extend(node)
        body = re.sub(r"<script.*?</script>|<style.*?</style>", "", source, flags=re.I | re.S)
        body = unescape(re.sub(r"<[^>]+>", " ", body))
        missing = [q for q in schema_questions if q.lower() not in body.lower()]
        if missing:
            errors.append(f"{len(missing)} FAQ schema question(s) missing from visible body")
    elif re.search(r"<h2[^>]*>\s*FAQs?\s*</h2>", source, re.I):
        warnings.append("visible FAQ section found without FAQPage schema")

    # Bare links are both an accessibility and Lighthouse SEO failure.
    bare_links = re.findall(
        r'<a\b[^>]*>\s*(read more|click here|here|more)\s*</a>', source, re.I
    )
    if bare_links:
        errors.append(f"{len(bare_links)} bare/non-descriptive link(s)")

    empty_links = re.findall(r'<a\b[^>]*>\s*</a>', source, re.I)
    if empty_links:
        errors.append(f"{len(empty_links)} empty link(s)")

    for image in re.findall(r"<img\b[^>]*>", source, re.I):
        if not re.search(r'\balt\s*=\s*["\'][^"\']+["\']', image, re.I):
            errors.append("image without non-empty alt text")
            break

    for pattern in INTERNAL_NOTE_PATTERNS:
        if re.search(pattern, source, re.I):
            warnings.append(f"internal/publish-blocking note found: {pattern}")

    # Page-specific guardrails.
    if "tours-shimla-manali-packages" in path.name:
        if "CollectionPage" in types and "ItemList" not in types:
            errors.append("category page missing ItemList schema")
        if re.search(r"Compare\s+39\b", source) and "2026" in title and not re.search(r"2027|2026-27", title):
            warnings.append("category year/count copy should match current live inventory")
        if not re.search(r"noindex", source, re.I):
            warnings.append("pagination noindex is a WordPress/Rank Math setting, not encoded in HTML")
    else:
        if "TouristTrip" in types and "Product" in types:
            warnings.append("both TouristTrip and Product schema present; check for duplicate entities")

    return errors, warnings


def main(argv: list[str]) -> int:
    targets: list[Path] = []
    for value in argv or ["."]:
        path = Path(value)
        if path.is_dir():
            targets.extend(sorted(path.glob("*.html")))
        elif path.is_file():
            targets.append(path)
        else:
            print(f"not found: {path}", file=sys.stderr)
            return 2

    total_errors = 0
    for path in targets:
        errors, warnings = audit(path)
        status = "FAIL" if errors else "PASS"
        print(f"{status}  {path}")
        for message in errors:
            print(f"  ERROR: {message}")
        for message in warnings:
            print(f"  WARN:  {message}")
        total_errors += len(errors)

    print(f"\nChecked {len(targets)} file(s); {total_errors} error(s).")
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
