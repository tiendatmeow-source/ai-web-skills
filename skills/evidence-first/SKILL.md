---
name: evidence-first
description: Work without guessing or subjective claims. Use for every task. Reproduce before fixing, measure before claiming, view before declaring done, and fix every warning and error immediately until tools report zero.
license: MIT
---

# Evidence First — no guessing, no subjective work

> Không chủ quan, không đoán bừa. Mọi kết luận phải có bằng chứng
> đo được. Mọi warning/error phát hiện phải sửa ngay, không biện
> minh cho qua.

AI work fails in two quiet ways: guessing (assuming what the user
wants, what the code does, what the page looks like) and subjective
claims ("looks good", "should work", "probably fine") without
evidence. This skill forbids both.

## The five rules

### 1. Reproduce before you fix

Never fix a bug you have not reproduced. Steps:

1. Run the failing command / open the failing page / trigger the
   failing interaction.
2. Capture the exact error, screenshot, or measurement.
3. Only then change code. One change per iteration.
4. Re-run the same reproduction. Confirm the error is gone.

If you cannot reproduce it, say so. Do not guess a fix.

### 2. Measure before you claim

Every claim needs a measurement behind it:

| Claim | Evidence required |
|-------|-------------------|
| "It works" | Command output, test result, or screenshot viewed |
| "It looks good" | Screenshot at 1440 + 390 that you actually viewed |
| "No errors" | Checker output: 0 FAIL, 0 WARN |
| "Fast enough" | Timing measurement (e.g. Playwright, Lighthouse) |
| "Accessible" | Keyboard walkthrough + contrast check |
| "Fixed" | Same reproduction as step 1, now passing |

Banned phrases without evidence: "should work", "probably fine",
"looks good", "I think", "likely", "seems". Replace each with the
measurement or with "I did not verify this because …".

### 3. Zero warnings, zero errors — fix immediately

When any tool reports a warning or error, fix it in the same session
before doing anything else. Do not ship with warnings "justified",
"noted", or "for later".

- `check.py` runs in **strict mode by default**: WARN counts as
  failure. The only passing result is **0 FAIL, 0 WARN**.
- Playwright: any console error, failed request, or overflow is a
  failure. Fix, re-screenshot, re-run.
- After every fix, re-run the full checker. A fix that creates a new
  warning is not a fix.

If a warning is a false positive (checker bug), fix the checker,
re-run, and show the corrected output. Never silence a warning by
deleting the check.

### 4. View before you declare done

- Screenshots: view both 1440×900 and 390×844 yourself. A screenshot
  you did not look at proves nothing.
- If you cannot view images in your environment, run the numeric
  checks (overflow, console errors, clipped text) and state clearly:
  "I could not view screenshots; numeric checks passed."
- Code: read the file you changed. Do not claim a change you did
  not read back.

### 5. Ask instead of assuming

When the brief is ambiguous, ask the user (or state the assumption
and its risk). Do not silently guess:

- Missing content → ask for it, or write simpler copy that needs
  no facts. Never invent numbers, names, or testimonials.
- Ambiguous design direction → propose one named concept and
  confirm, or follow the brief's own words exactly.
- Unclear scope → do the smallest verifiable version and say what
  you left out.

## The evidence report (end every task with this)

```
Reproduced:   [exact command / page / interaction + result]
Measured:     [checker output, screenshot sizes, timings]
Fixed:        [each warning/error + the change that fixed it]
Re-verified:  [same reproduction, now passing: output]
Not verified: [what you could not check, and why]
```

If any line is empty, the task is not done.

For every completed web page, this evidence summary must also be
saved as a Markdown deliverable using `docs/REPORT-TEMPLATE.md`,
verified with `tools/verify-report.py`, and presented to the user.
Follow `skills/mandatory-report/SKILL.md`. A response-only summary
is not a substitute for the report file.

## Vietnamese summary

- Không đoán ý người dùng, không đoán code chạy đúng, không đoán
  trang hiển thị đẹp. Đo, chụp, chạy, xem — rồi mới kết luận.
- Warning = lỗi. Phát hiện là sửa ngay trong cùng phiên, chạy lại
  checker đến khi **0 FAIL, 0 WARN** mới được bàn giao.
- Không dùng từ "chắc là", "có vẻ", "nên được". Thay bằng số đo
  hoặc câu "mình chưa kiểm tra vì …".
- Không kiểm tra được thì nói rõ, không bịa kết quả.

## Checklist

- [ ] Every bug reproduced before fixing (exact output captured)
- [ ] Every claim backed by a measurement, screenshot, or output
- [ ] Checker: 0 FAIL, 0 WARN (strict mode), re-run after last fix
- [ ] Screenshots viewed (or numeric checks + honest statement)
- [ ] No banned phrases ("should work", "looks good") without evidence
- [ ] Evidence report written; "Not verified" line is honest
