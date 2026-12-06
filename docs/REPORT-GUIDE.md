# Report Guide — viết và kiểm chứng báo cáo MD

Companion to `skills/mandatory-report/SKILL.md`. How to write a
report that passes verification, and how to verify anyone's report.

## Writing a report that passes

1. **Run tools first, write second.** Checker, Playwright, tests —
   capture real output, then paste it into the report. Never write
   numbers from memory.
2. **Fill all 8 sections** from `docs/REPORT-TEMPLATE.md`.
   "Không áp dụng" is allowed only with a reason, and never for
   sections 2–6.
3. **Claims must match reality.** The verifier compares the
   report's checker claim against the page's real check results.
   A false claim fails the whole report.
4. **List every fix.** Each warning/error found during the task
   gets a row in "Fixed" with the change and the re-check output.
5. **Be honest in "Not verified".** Naming what you did not check
   is required. An empty "Not verified" is treated as a lie.
6. Declare the human/agent that made the page and keep the generated
   SHA-256. This links the report to exact page bytes; it does not
   authenticate the named person or prove screenshots are genuine.

## Verifying a report — web verifier

Open `examples/report-verifier.html` in a browser:

1. Paste (or upload) the page HTML into the left panel.
2. Paste (or upload) the report MD into the right panel.
3. Click **Kiểm chứng**. The verifier checks:
   - All 8 required headings present (EN/VI headings accepted)
   - Checker claim present and matching a fresh static scan of the page
   - Static scan has 0 FAIL / 0 WARN
   - Author/agent declared and page SHA-256 matches exactly
   - Screenshot viewports 1440 + 390 mentioned
   - No known subjective phrases or report placeholders
4. Verdict: **ĐẠT** only if every critical check passes and claims
   match reality. Otherwise **CHƯA ĐẠT** with a reason list.
5. Export the verification report (download MD) or copy it.

Use **Nạp ví dụ** to load a synthetic passing example. It is demo
data, not evidence of a real build. Edit the report to test failure
cases, for example change the SHA-256 or a checker count.

**Limits:** authorship is self-declared, not cryptographically
verified. SHA-256 proves the report references these exact page bytes,
not who created them or whether screenshots are genuine. The web tool
checks that screenshot viewport sizes are mentioned, not the image
pixels; visually open both screenshots yourself. It performs a
browser-side mirror of the static checker; the terminal script is the
source of truth for the exact repository checker version.

## Verifying a report — terminal

```bash
python3 tools/verify-report.py <page.html> <report.md>
# exit 0 = ĐẠT, exit 1 = CHƯA ĐẠT (reasons printed)
python3 tools/verify-report.py <page.html> <report.md> --json  # machine-readable
```

## Generating a report scaffold

```bash
python3 tools/generate-report.py <page.html> --name "trang-gioi-thieu"
# Creates BAO-CAO-trang-gioi-thieu-<date>.md with real checker output
# already pasted in section 3. Fill the remaining sections by hand.
```

## Common verification failures

| Failure | Meaning | Fix |
|---------|---------|-----|
| Missing section | Report skipped a required part | Fill it from the template |
| Claim mismatch | Report says 0 WARN, page actually has warnings | Fix the page, re-run checker, update report |
| No screenshot mention | No visual proof claimed | Screenshot at 1440 + 390, view, record |
| Subjective phrase | "Looks good" without evidence | Replace with measurement/screenshot |
| Empty "Not verified" | Claims everything checked | List what was not checked, honestly |
