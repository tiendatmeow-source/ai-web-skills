#!/usr/bin/env python3
"""
generate-report.py — scaffold a mandatory Markdown report for a page.

Runs check.py on the page, pastes the real output into section 3 of
the report template, and writes BAO-CAO-<name>-<date>.md.
Fill the remaining sections by hand, then verify with
verify-report.py or examples/report-verifier.html.

Usage:
    python3 tools/generate-report.py <page.html> [--name <slug>] [--out <file>]
"""
import argparse
import hashlib
import subprocess
import sys
from datetime import date
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--name", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    page = Path(args.page)
    if not page.exists():
        print(f"File not found: {page}")
        sys.exit(2)
    slug = args.name or page.stem
    today = date.today().isoformat()
    out = Path(args.out) if args.out else Path(f"BAO-CAO-{slug}-{today}.md")

    checker = Path(__file__).resolve().parent / "check.py"
    r = subprocess.run([sys.executable, str(checker), str(page)],
                       capture_output=True, text=True)
    checker_out = (r.stdout + r.stderr).strip()

    template = Path(__file__).resolve().parent.parent / "docs" / "REPORT-TEMPLATE.md"
    text = template.read_text(encoding="utf-8") if template.exists() else "# Báo cáo\n"
    text = text.replace("<Tên trang>", slug).replace("<YYYY-MM-DD>", today)
    text = text.replace("<tên file HTML, đường dẫn>", str(page))
    digest = hashlib.sha256(page.read_bytes()).hexdigest()
    text = text.replace("<64 ký tự hex — được generate-report.py điền>", digest)
    text = text.replace("<dán output thật — phải 0 FAIL, 0 WARN>", checker_out)
    text = text.replace("<trang>", str(page)).replace("<báo-cáo-này.md>", out.name)
    out.write_text(text, encoding="utf-8")
    print(f"Created: {out}")
    print("Next: fill sections 1, 2, 4, 5, 6, 7 by hand (section 3 has real checker output).")
    print(f"Then verify: python3 tools/verify-report.py {page} {out}")


if __name__ == "__main__":
    main()
