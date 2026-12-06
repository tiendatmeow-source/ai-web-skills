# Prompt Templates — for AI agents and humans

Copy-paste prompts that load the right skills and enforce the
workflow. Replace the bracketed parts. Vietnamese versions included
because the repo's examples are Vietnamese-first.

## 1. New page from scratch (EN)

```
Build a [landing page / dashboard / portfolio] for [subject],
audience [audience], job [one job].

Use skills: frontend-design-pro, human-copywriting, humanizer.
Follow docs/AI-WORKFLOW.md in order:
1. Write the 16-field build brief first, review it against the ban
   list, then code.
2. Draft copy first, humanize it, verify no invented numbers.
3. Build single-file, no external requests.
4. Run tools/check.py (0 FAIL required).
5. Playwright: screenshot at 1440x900 and 390x844, VIEW both,
   fix one issue at a time, re-screenshot.
6. Report: screenshots showed / checker said / fixed / not checked.
```

## 2. New page from scratch (VI)

```
Làm một [landing page / dashboard / portfolio] cho [chủ đề],
khán giả [đối tượng], mục tiêu [một việc duy nhất].

Dùng skill: frontend-design-pro, human-copywriting, humanizer.
Làm theo docs/AI-WORKFLOW.md theo thứ tự:
1. Viết brief 16 mục trước, rà soát với danh sách cấm, rồi mới code.
2. Viết copy trước, humanize, kiểm tra không bịa số liệu.
3. Build một file duy nhất, không gọi tài nguyên ngoài.
4. Chạy tools/check.py (0 FAIL).
5. Playwright: chụp 1440x900 và 390x844, XEM cả hai ảnh,
   sửa từng lỗi một, chụp lại sau mỗi lần sửa.
6. Báo cáo: ảnh chụp cho thấy gì / checker nói gì / đã sửa gì /
   chưa kiểm tra gì.
```

## 3. Redesign existing page

```
Redesign [page] keeping the content. New concept: [archetype or
tradition]. Keep the palette constraints: [hex values or "free"].

Use skills: frontend-design-pro, design-review,
playwright-visual-check. Screenshot the current page at 1440 and
390 first, list what is wrong, then rebuild. Compare before/after
screenshots in your report.
```

## 4. Fix mobile layout

```
The page breaks on mobile. Use skills: mobile-first-design,
playwright-visual-check.

1. Screenshot at 390x844, view it, list every issue.
2. Fix one issue at a time, re-screenshot after each.
3. Confirm: no horizontal overflow at 320px, targets >= 44px,
   inputs >= 16px, safe areas respected.
```

## 5. Humanize existing copy

```
Humanize the copy in [file/section]. Use skills: humanizer,
human-copywriting.

Keep every fact, name, number, and date. Return: the rewrite,
tells that survived, and the final version. For Vietnamese copy,
apply the same rules (no "Không chỉ X mà còn Y", no filler).
```

## 6. Visual QA only

```
QA this page: [URL or file]. Use skills: playwright-visual-check,
design-review, content-honesty.

Screenshot at 1440x900 and 390x844, view both, run tools/check.py,
check the known failure list, verify every number is sourced.
Report with evidence. Do not change the design.
```

## 7. Add motion to an existing page

```
Add motion to [page] using skills: motion-and-interaction,
frontend-design-pro.

Name each mechanism, easing token, and duration first. One
orchestrated entrance only. Canvas must pause when hidden.
Reduced motion gets a designed static version. Screenshot before
and after at 1440 and 390.
```
