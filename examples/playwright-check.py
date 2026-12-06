#!/usr/bin/env python3
"""playwright-check.py — Playwright visual check for AI agents (Python).

Usage: python3 examples/playwright-check.py http://localhost:8000/page.html
Output: screenshots/ + console report. Exit 1 on any failure.
Requires: pip install playwright && playwright install chromium
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000/examples/trang-gioi-thieu.html"
SIZES = [("desktop-1440", 1440, 900), ("mobile-390", 390, 844)]

Path("screenshots").mkdir(exist_ok=True)
failures = 0

with sync_playwright() as p:
    browser = p.chromium.launch()
    for name, width, height in SIZES:
        page = browser.new_page(viewport={"width": width, "height": height})
        errors = []
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("requestfailed", lambda r: errors.append("REQ FAILED: " + r.url))

        page.goto(URL, wait_until="networkidle")
        page.wait_for_timeout(800)
        page.screenshot(path=f"screenshots/{name}.png", full_page=True)

        overflow = page.evaluate(
            "() => document.documentElement.scrollWidth > document.documentElement.clientWidth"
        )
        clipped = page.evaluate(
            """() => [...document.querySelectorAll('*')]
                .filter(el => el.scrollWidth > el.clientWidth + 1
                    && getComputedStyle(el).overflowX === 'hidden')
                .slice(0, 5)
                .map(el => el.tagName + '.' + (el.className || '')
                    + ' :: ' + el.textContent.slice(0, 40))"""
        )

        print(f"\n[{name}] {width}x{height}")
        print(f"  console errors: {len(errors)}")
        for e in errors:
            print(f"    ! {e}")
        print(f"  horizontal overflow: {overflow}")
        print(f"  clipped elements: {len(clipped)}")
        for c in clipped:
            print(f"    ! {c}")

        if errors or overflow:
            failures += 1
        page.close()
    browser.close()

print("\nFAIL: view screenshots/ and fix." if failures else "\nPASS: all sizes clean. View screenshots/ to confirm visually.")
sys.exit(1 if failures else 0)
