#!/usr/bin/env python3
"""Create a clean standalone HTML draft and synchronize visible FAQs to schema.

Usage:
    python3 scripts/prepare_publish.py INPUT.html OUTPUT.html CANONICAL_URL

- removes HTML comments (internal Rank Math / publishing notes)
- adds an explicit canonical link when missing
- rebuilds FAQPage JSON-LD from the visible .faq-item blocks
- never changes prices, claims, or body copy
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path


def plain(fragment: str) -> str:
    fragment = re.sub(r"<br\s*/?>", " ", fragment, flags=re.I)
    fragment = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(fragment)).strip()


def faq_page(source: str) -> dict | None:
    questions: list[dict] = []
    for block in re.findall(
        r'<div\s+class=["\']faq-item["\'][^>]*>(.*?)</div>', source, re.I | re.S
    ):
        match = re.search(
            r"<(?:strong|h3)\b[^>]*>(.*?)</(?:strong|h3)>(.*)",
            block,
            re.I | re.S,
        )
        if not match:
            continue
        name = re.sub(r"^\s*\d+[.)]\s*", "", plain(match.group(1)))
        answer = plain(match.group(2))
        if name and answer:
            questions.append(
                {
                    "@type": "Question",
                    "name": name,
                    "acceptedAnswer": {"@type": "Answer", "text": answer},
                }
            )
    if not questions:
        return None
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": questions,
    }


def main() -> int:
    if len(sys.argv) != 4:
        print(__doc__)
        return 2
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    canonical = sys.argv[3]
    source = src.read_text(encoding="utf-8")

    source = re.sub(r"<!--.*?-->", "", source, flags=re.S)
    source = re.sub(
        r'<link\s+rel=["\']canonical["\'][^>]*>',
        f'<link rel="canonical" href="{html.escape(canonical, quote=True)}">',
        source,
        flags=re.I,
    )
    if not re.search(r'<link\s+rel=["\']canonical["\']', source, re.I):
        source = source.replace("</head>", f'  <link rel="canonical" href="{html.escape(canonical, quote=True)}">\n</head>', 1)

    faq = faq_page(source)
    if faq:
        rendered = json.dumps(faq, ensure_ascii=False, indent=2)
        pattern = r'<script[^>]+application/ld\+json[^>]*>.*?</script>'
        replaced = False
        for raw in re.findall(pattern, source, re.I | re.S):
            try:
                node = json.loads(html.unescape(re.sub(r"^.*?>|</script>$", "", raw, flags=re.S)))
            except (json.JSONDecodeError, ValueError):
                continue
            if isinstance(node, dict) and node.get("@type") == "FAQPage":
                source = source.replace(raw, f'<script type="application/ld+json">\n{rendered}\n</script>', 1)
                replaced = True
                break
        if not replaced:
            source = source.replace("</head>", f'<script type="application/ld+json">\n{rendered}\n</script>\n</head>', 1)
    else:
        print("warning: no visible .faq-item blocks found", file=sys.stderr)

    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(source, encoding="utf-8")
    print(f"wrote {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
