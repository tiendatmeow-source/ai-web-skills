---
name: design-review
description: Review your own design work with evidence. Screenshot at 1440 and 390, run the checker, verify content honesty, and fix one issue at a time. Use before declaring any page done.
license: MIT
---

# Design Review — evidence, not vibes

Use `skills/design-intelligence/SKILL.md` and
`docs/DESIGN-REVIEW-RUBRIC.md` alongside this page. Diagnose actual
product/UI issues; don't confuse a personal aesthetic preference with
a functional defect. Preserve working behavior during redesign.

"I think it looks good" is not a review. A review is a screenshot you
looked at, a checker you ran, and a fix list you worked through.

## The review loop

1. **Screenshot** at 1440×900 and 390×844 (Playwright — see
   `skills/playwright-visual-check/SKILL.md`).
2. **Look at both images.** Read them like a stranger who has never
   seen the brief. What do you notice first? What is confusing?
3. **Run the checker:** `python3 tools/check.py page.html`
   (strict mode). **0 FAIL, 0 WARN required.** Fix every warning
   immediately — never ship with warnings "justified". If a warning
   is a checker bug, fix the checker and re-run. See
   `skills/evidence-first/SKILL.md`.
4. **Fix one issue**, re-screenshot, repeat. Record what each
   screenshot showed and what changed.
5. **Verify content honesty** (see `skills/content-honesty/SKILL.md`):
   every number sourced, no placeholders.
6. **Verify keyboard + reduced motion + dark mode** if present.

## Known failure list (from real Fable 5.2 sessions)

Check these specifically — they recur across models:

- Lost side gutters (content touching screen edges)
- Tiny price/figure text that becomes unreadable on mobile
- A tag or badge covering a date chip or label
- Truncated labels on mobile (text cut mid-word)
- Footer column orphaned on its own row
- Blank full-page screenshots (sections hidden until scroll)
- Invented stats and `PLACEHOLDER` labels
- Same cream + serif + slanted-word look as every other AI page

## Review against the brief

Re-read the build brief (16 fields, in
`skills/frontend-design-pro/SKILL.md`). For each field, point to where
the page implements it. If a field is missing, that is the bug — fix
the page or amend the brief with a reason. Never silently drift.

## How to report a review

End with the mandatory Markdown report, not just a response summary:

- Copy `docs/REPORT-TEMPLATE.md` to `BAO-CAO-<ten>-<date>.md`.
- Include screenshot findings, exact checker output, every fix, and
  what you could not check.
- Verify the file with `tools/verify-report.py` (ĐẠT required).
- Present the report file to the user. Follow
  `skills/mandatory-report/SKILL.md`.

Then give a short response summary that links the report by filename.

## Checklist

- [ ] Screenshots at 1440 + 390 viewed by the reviewer
- [ ] Checker (strict): 0 FAIL, 0 WARN — every warning fixed, re-run clean
- [ ] Known failure list checked item by item
- [ ] Brief fields each pointed to in the implementation
- [ ] Keyboard, reduced motion, dark mode verified
- [ ] Fix list recorded with before/after evidence
- [ ] Mandatory MD report created, verified, and presented to user
