#!/usr/bin/env python3
"""
check.py — frontend-design-pro self-check scanner (zero-warning edition).

Scans a single-file HTML page for the tells and floors defined in
SKILL.md. Zero-warning policy (evidence-first skill): WARN counts as
failure. The only passing result is 0 FAIL, 0 WARN. Fix every warning
immediately; never ship with warnings "justified".

Usage:
    python3 check.py your-page.html [--strict] [--no-strict]

--strict (default): WARN = FAIL, exit 1 if any WARN or FAIL.
--no-strict: legacy mode, WARN does not fail the run (not for shipping).
"""
import re
import sys
from pathlib import Path


def check(html: str, name: str, strict: bool = True):
    results = []  # (level, message) level in PASS/WARN/FAIL

    def add(level, msg):
        results.append((level, msg))

    low = html.lower()

    # 1. External requests (single-file floor)
    ext = re.findall(r'https?://[^\s"\'<>]+', html)
    ext = [u for u in ext if "w3.org" not in u and "schema.org" not in u]
    if ext:
        add("WARN", f"External URLs found ({len(ext)}): {ext[:3]} — remove them or justify in brief, then re-run")
    else:
        add("PASS", "No external requests — fully self-contained")

    # 2. Placeholders / invented content markers
    # NOTE: the HTML `placeholder` *attribute* is legitimate. Only flag
    # placeholder *labels* left in visible copy.
    visible = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", visible)
    found_ph = False
    for pat in [r"\bPLACEHOLDER\b", r"lorem ipsum", r"\bTODO\s*:", r"\bXXX\b"]:
        if re.search(pat, visible, flags=re.I if "lorem" in pat.lower() else 0):
            add("FAIL", f"Found placeholder marker in copy: {pat!r} — ship real content")
            found_ph = True
    if not found_ph:
        add("PASS", "No placeholder labels / lorem / TODO in copy (input placeholder attributes are fine)")

    # 3. Banned default hex values (SKILL.md §4 #1-2)
    banned = False
    for hexv, label in [("#f4f1ea", "warm cream"), ("#d97757", "terracotta"),
                        ("#0b0b0b", "tinted near-black")]:
        if hexv in low:
            add("WARN", f"Banned default hex {hexv} ({label}) — replace with a named colour from the brief, then re-run")
            banned = True
    if not banned:
        add("PASS", "No banned default hex values")

    # 4. ALL-CAPS eyebrow labels
    if re.search(r"text-transform\s*:\s*uppercase", low):
        add("WARN", "text-transform: uppercase found — remove ALL-CAPS labels (§4 #5), then re-run")
    else:
        add("PASS", "No ALL-CAPS label treatment")

    # 5. Monospace labels
    mono = re.findall(r"font-family\s*:[^;]*monospace[^;]*;", low)
    if mono:
        add("WARN", f"Monospace font-family used {len(mono)}x — restrict to code/data (§4 #8), then re-run")
    else:
        add("PASS", "No monospace label treatment")

    # 6. Radius system — parse declarations properly.
    # Ignore var()/inherit (token reuse) and blob-morph keyframes
    # (values containing '/'), which are a named mechanism.
    raw_radii = re.findall(r"border-radius\s*:\s*([^;{}]+);", low)
    simple_radii = set()
    for r in raw_radii:
        r = r.strip()
        if "var(" in r or r == "inherit" or "/" in r:
            continue
        simple_radii.add(re.sub(r"\s+", " ", r))
    if len(simple_radii) > 6:
        add("WARN", f"{len(simple_radii)} distinct simple border-radius values {sorted(simple_radii)} — consolidate to tokens (panel / pill / circle / small), then re-run")
    else:
        add("PASS", f"Radius system: {len(simple_radii)} distinct simple values {sorted(simple_radii)} (tokens + blob morph excluded)")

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

    # 8. Invented-stat smell: % figures in *visible copy* only
    copy_only = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    copy_only = re.sub(r"<[^>]+>", " ", copy_only)
    stats = re.findall(r"\b\d{1,3}(?:\.\d+)?\s*%", copy_only)
    if stats:
        add("WARN", f"Percentage figures in copy {stats[:5]} — source or remove every figure, then re-run")
    else:
        add("PASS", "No percentage figures to verify")

    # 9. Gradient discipline: count background gradients only
    # (mask-image is not decoration; token definitions count once each
    # because usages reference var(--grad-*) instead of repeating them)
    bg_grads = 0
    for decl in re.findall(r"background(?:-image)?\s*:\s*([^;{}]+);", low):
        bg_grads += decl.count("linear-gradient(") + decl.count("radial-gradient(")
    if bg_grads > 12:
        add("WARN", f"{bg_grads} background gradients — consolidate into --grad-* tokens (material only), then re-run")
    else:
        add("PASS", f"Gradient usage restrained ({bg_grads} background gradients, masks excluded)")

    # 10. HTML structure sanity
    opens = len(re.findall(r"<(div|section|main|header|footer|form|button)\b", low))
    closes = len(re.findall(r"</(div|section|main|header|footer|form|button)>", low))
    if opens == closes:
        add("PASS", f"Tag balance OK ({opens} open / {closes} close for major tags)")
    else:
        add("WARN", f"Tag balance differs: {opens} open vs {closes} close — validate markup, then re-run")

    print(f"\n=== check.py — {name} ({'strict' if strict else 'legacy'}) ===\n")
    fails = warns = 0
    for level, msg in results:
        mark = {"PASS": "✓", "WARN": "!", "FAIL": "✗"}[level]
        print(f"[{mark}] {level:4}  {msg}")
        if level == "FAIL":
            fails += 1
        elif level == "WARN":
            warns += 1
    print(f"\n{len(results)} checks — {fails} FAIL, {warns} WARN, "
          f"{sum(1 for r in results if r[0]=='PASS')} PASS")
    if strict and warns:
        print("Zero-warning policy: WARN counts as failure. Fix every warning and re-run.")
    return fails + (warns if strict else 0)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    strict = "--no-strict" not in sys.argv
    if not args:
        print("Usage: python3 check.py your-page.html [--strict|--no-strict]")
        sys.exit(2)
    path = Path(args[0])
    if not path.exists():
        print(f"File not found: {path}")
        sys.exit(2)
    html = path.read_text(encoding="utf-8")
    sys.exit(1 if check(html, str(path), strict=strict) else 0)
