#!/usr/bin/env python3
"""Workspace intake gate for the agency-project-audit skill.

Stdlib only. No network. Commands:
  check <workspace>   inventory the workspace and detect GSC row caps
  init  <workspace> <PROJECT_NAME>   scaffold the expected folder skeleton

Envelope shape follows the DoddleOS convention: ok, evidence, completeness,
checks, findings, error.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

VERSION = "1.0.0"

EXEC_FILES = [
    "execution/00-README.md", "execution/01-MASTER-PLAN.md",
    "execution/02-ISSUE-REGISTER.csv", "execution/03-DECISION-LOG.md",
    "execution/04-VERIFICATION.md", "execution/05-CHANGELOG.md",
    "execution/measurement/_TEMPLATE.md",
]
CONTENT_FILES = [
    "content/00-README.md", "content/00-CONTENT-STRATEGY.md",
    "content/01-WEBSITE-CONTENT-PLAN.md", "content/02-EDITORIAL-CALENDAR.csv",
    "content/04-SOCIAL-MEDIA-PLAN.md", "content/05-SOCIAL-CALENDAR.csv",
    "content/GBP-OPTIMISATION-PLAN.md", "content/06-GBP-POST-PLAN.md",
]
GSC_PAT = re.compile(r"(search console|gsc|sas_2026|performance-on-search)", re.I)
GBP_PAT = re.compile(r"(gmb|gbp|google business)", re.I)


def _num(value: str) -> float:
    try:
        return float(str(value).replace("%", "").replace(",", "").strip())
    except (TypeError, ValueError):
        return 0.0


def _gsc(path: Path) -> dict:
    with path.open(encoding="utf-8-sig", errors="replace", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames or "Clicks" not in reader.fieldnames:
            return {"file": path.name, "rows": 0, "error": "not a GSC Performance export"}
        rows = list(reader)
    clicks = [_num(r.get("Clicks")) for r in rows]
    dates = [r.get("Date", "") for r in rows if r.get("Date")]
    with_clicks = [1 if c >= 1 else 0 for c in clicks]
    first_zero = with_clicks.index(0) if 0 in with_clicks else len(with_clicks)
    monotone = all(a >= b for a, b in zip(with_clicks, with_clicks[1:]))
    capped = len(rows) >= 25000 and monotone and first_zero < len(rows)
    return {
        "file": str(path),
        "rows": len(rows),
        "queries": len({r.get("Query", "") for r in rows}),
        "pages": len({r.get("Page", "") for r in rows}),
        "date_min": min(dates) if dates else None,
        "date_max": max(dates) if dates else None,
        "clicks_total": round(sum(clicks)),
        "click_bearing_rows": sum(with_clicks),
        "zero_click_rows": len(rows) - sum(with_clicks),
        "max_clicks_per_row": max(clicks) if clicks else 0,
        "click_sequence_monotone": monotone,
        "capped": capped,
        "implication": (
            "clicks complete; impressions truncated; CTR is an upper bound"
            if capped else "no row cap detected"
        ),
    }


def check(workspace: Path) -> dict:
    files = [p for p in workspace.rglob("*") if p.is_file() and ".git" not in p.parts]
    gsc = [
        _gsc(p)
        for p in files
        if p.suffix.lower() == ".csv"
        and (GSC_PAT.search(p.name) or GSC_PAT.search(p.parent.name))
    ]
    gbp = [str(p) for p in files if GBP_PAT.search(p.name) and p.suffix.lower() in {".csv", ".xlsx", ".json"}]
    present = []
    for rel in EXEC_FILES + CONTENT_FILES + ["AGENTS.md"]:
        present.append({"path": rel, "exists": (workspace / rel).exists()})
    reports = [str(p) for p in files if "FULL_PROJECT_AUDIT" in p.name]
    cards = len([p for p in files if p.parent.name == "issues" and p.suffix == ".md"])

    missing = [p["path"] for p in present if not p["exists"]]
    checks = {
        "gsc_exports": len(gsc),
        "gbp_exports": len(gbp),
        "evidence_record": len(reports),
        "issue_cards": cards,
        "execution_files": sum(1 for p in present if p["path"].startswith("execution/") and p["exists"]),
        "content_files": sum(1 for p in present if p["path"].startswith("content/") and p["exists"]),
        "agents_md": (workspace / "AGENTS.md").exists(),
    }
    findings = []
    if not gsc:
        findings.append({"id": "intake.gsc", "severity": "high", "detail": "no GSC export found"})
    for g in gsc:
        if g.get("capped"):
            findings.append({
                "id": "intake.gsc_cap", "severity": "high",
                "detail": f"{Path(g['file']).name}: 25k cap; CTR is an upper bound",
            })
    if not gbp:
        findings.append({"id": "intake.gbp", "severity": "medium", "detail": "no GBP export found"})
    if not reports:
        findings.append({"id": "handoff.report", "severity": "high", "detail": "no evidence record found"})
    if cards == 0:
        findings.append({"id": "handoff.cards", "severity": "medium", "detail": "no issue cards found"})

    return {
        "ok": True,
        "command": "check",
        "target": str(workspace),
        "toolkit_version": VERSION,
        "evidence": {"stamp": "CURRENT", "source": "workspace filesystem", "files_scanned": len(files)},
        "completeness": {
            "signals": f"{len([v for v in checks.values() if v])}/7",
            "missing": missing,
        },
        "checks": checks,
        "gsc": gsc,
        "gbp": gbp,
        "reports": reports,
        "findings": findings,
        "error": None,
    }


def init(workspace: Path, name: str) -> dict:
    created = []
    for rel in EXEC_FILES + CONTENT_FILES + [
        f"{name}_FULL_PROJECT_AUDIT.md", "AGENTS.md", "DODDLE_SKILLS_INSTALLED.md",
    ]:
        target = workspace / rel
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(f"# {target.name}\n\nTODO\n", encoding="utf-8")
            created.append(rel)
    return {"ok": True, "command": "init", "target": str(workspace), "created": created}


def main() -> int:
    if len(sys.argv) < 3:
        print(json.dumps({"ok": False, "error": {"message": "usage: agency_audit.py check|init <workspace> [NAME]"}}))
        return 2
    cmd, ws = sys.argv[1], Path(sys.argv[2]).expanduser().resolve()
    if not ws.is_dir():
        print(json.dumps({"ok": False, "error": {"message": f"not a directory: {ws}"}}))
        return 2
    result = check(ws) if cmd == "check" else init(ws, sys.argv[3] if len(sys.argv) > 3 else "PROJECT")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
