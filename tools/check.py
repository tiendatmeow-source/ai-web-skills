#!/usr/bin/env python3
"""
check.py — frontend-design-pro self-check scanner.

Scans a single-file HTML page for the tells and floors defined in
SKILL.md (Fable-grade edition, 2026-12-06).

Usage:
    python3 check.py your-page.html

Exit code 0 = no FAILs (WARNs allowed), 1 = at least one FAIL.
"""
import re
import sys
from pathlib import Path


def check(html: str, name: str):
    results = []  # (level, message) level in PASS/WARN/FAIL

    def add(level, msg):
        results.append((level, msg))

    low = html.lower()

    # 1. External requests (single-file floor)
    ext = re.findall(r'https?://[^\s"\'<>]+', html)
    # ignore xmlns / w3.org namespaces which are not network fetches
    ext = [u for u in ext if "w3.org" not in u and "schema.org" not in u]
    if ext:
        add("WARN", f"External URLs found ({len(ext)}): {ext[:3]} — brief must justify them")
    else:
        add("PASS", "No external requests — fully self-contained")

    # 2. Placeholders / invented content markers
    # NOTE: the HTML `placeholder` *attribute* (input hint text) is legitimate.
    # Only flag placeholder *labels* left in visible copy: uppercase
    # PLACEHOLDER text, lorem ipsum, TODO markers.
    visible = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", visible)
    for pat in [r"\bPLACEHOLDER\b", r"lorem ipsum", r"\bTODO\s*:", r"\bXXX\b"]:
        if re.search(pat, visible, flags=re.I if "lorem" in pat.lower() else 0):
            add("FAIL", f"Found placeholder marker in copy: {pat!r} — ship real content")
    if not any(r[0] == "FAIL" and "placeholder marker" in r[1] for r in results):
        add("PASS", "No placeholder labels / lorem / TODO in copy (input placeholder attributes are fine)")

    # 3. Banned default hex values (SKILL.md §4 #1-2)
    for hexv, label in [("#f4f1ea", "warm cream"), ("#d97757", "terracotta"),
                        ("#0b0b0b", "tinted near-black")]:
        if hexv in low:
            add("WARN", f"Banned default hex {hexv} ({label}) — name your actual colour or justify it")
    if not any(r[0] == "WARN" and "Banned" in r[1] for r in results):
        add("PASS", "No banned default hex values")

    # 4. ALL-CAPS eyebrow labels (text-transform: uppercase on small text)
    if re.search(r"text-transform\s*:\s*uppercase", low):
        add("WARN", "text-transform: uppercase found — check for ALL-CAPS eyebrow labels (§4 #5)")
    else:
        add("PASS", "No ALL-CAPS label treatment")

    # 5. Monospace labels (mono font used outside code/data)
    mono = re.findall(r"font-family\s*:[^;]*monospace[^;]*;", low)
    if mono:
        add("WARN", f"Monospace font-family used {len(mono)}x — restrict to code/data (§4 #8)")
    else:
        add("PASS", "No monospace label treatment")

    # 6. Radius consistency — report distinct border-radius values
    radii = sorted(set(re.findall(r"border-radius\s*:\s*([^;]+);", low)))
    if len(radii) > 6:
        add("WARN", f"{len(radii)} distinct border-radius values — brief should name one panel radius + justified pills")
    else:
        add("PASS", f"Radius system: {len(radii)} distinct values {radii}")

    # 7. Required floors
    floors = [
        ("viewport meta", r'name="viewport"'),
        ("viewport-fit=cover", r"viewport-fit=cover"),
        ("prefers-reduced-motion", r"prefers-reduced-motion"),
        ("visible focus style", r":focus-visible"),
        ("aria-live region", r"aria-live"),
        ("lang attribute", r'<html[^>]*lang='),
        ("skip link or main landmark", r"skip-link|<main"),
        ("safe-area insets", r"safe-area-inset"),
        ("16px+ input font (iOS zoom)", r"font-size\s*:\s*16px"),
        ("touch targets >=44px", r"min-height\s*:\s*(4[4-9]|5\d|6\d)px"),
        ("fluid type clamp()", r"clamp\("),
        ("backdrop-filter fallback", r"@supports not"),
    ]
    for label, pat in floors:
        if re.search(pat, low):
            add("PASS", f"Floor present: {label}")
        else:
            add("FAIL", f"Floor missing: {label}")

    # 8. Invented-stat smell: big % / $ figures in *visible copy* only
    # (CSS percentages like width:100% are not claims — strip style/script first)
    copy_only = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    copy_only = re.sub(r"<[^>]+>", " ", copy_only)
    stats = re.findall(r"\b\d{1,3}(?:\.\d+)?\s*%", copy_only)
    if stats:
        add("WARN", f"Percentage figures found {stats[:5]} — verify every number is sourced (§4 #12)")
    else:
        add("PASS", "No percentage figures to verify")

    # 9. Gradient discipline: count gradient usages
    grads = len(re.findall(r"linear-gradient|radial-gradient", low))
    if grads > 12:
        add("WARN", f"{grads} gradients — check they are material, not decoration (§4 #11)")
    else:
        add("PASS", f"Gradient usage restrained ({grads})")

    # 10. HTML structure sanity
    opens = len(re.findall(r"<(div|section|main|header|footer|form|button)\b", low))
    closes = len(re.findall(r"</(div|section|main|header|footer|form|button)>", low))
    if opens == closes:
        add("PASS", f"Tag balance OK ({opens} open / {closes} close for major tags)")
    else:
        add("WARN", f"Tag balance differs: {opens} open vs {closes} close — validate markup")

    print(f"\n=== check.py — {name} ===\n")
    fails = 0
    for level, msg in results:
        mark = {"PASS": "✓", "WARN": "!", "FAIL": "✗"}[level]
        print(f"[{mark}] {level:4}  {msg}")
        if level == "FAIL":
            fails += 1
    print(f"\n{len(results)} checks — {fails} FAIL, "
          f"{sum(1 for r in results if r[0]=='WARN')} WARN, "
          f"{sum(1 for r in results if r[0]=='PASS')} PASS")
    return fails


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 check.py your-page.html")
        sys.exit(2)
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"File not found: {path}")
        sys.exit(2)
    html = path.read_text(encoding="utf-8")
    sys.exit(1 if check(html, str(path)) else 0)
