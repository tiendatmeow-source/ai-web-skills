# Prompt Templates — use the shared design system

Copy/paste and replace bracketed facts. Every visual task uses the
shared evidence workflow. After any completed web task, create, verify,
and present a Markdown report (`skills/mandatory-report/SKILL.md`).

## 1. New web experience (English)

```text
Build [artifact] for [product/audience] so people can [primary job].
Known facts/assets: [sources/files]. Constraints: [brand, stack,
content, accessibility, launch]. Unknowns: [list]. Creative freedom:
[what is open].

Load design-intelligence + frontend-design-pro, then only the
specialist skills needed. Detect and preserve the actual stack.
First establish product truth, map user questions/content/actions/
states, and write docs/DESIGN-BRIEF-TEMPLATE.md plus the 16-field
brief. Pick a product-specific direction; say what makes it unique,
what remains quiet, and which facts you intentionally exclude. Do not
invent features, testimonials, statistics, imagery provenance, or UI.

Build responsively in the existing stack. Cover accessibility and
loading/empty/error/success states. Run strict static checks, test the
real browser/keyboard/primary flow, inspect desktop and mobile
screenshots, fix each issue from evidence, and re-test. Finish by
creating BAO-CAO-<slug>-<date>.md from docs/REPORT-TEMPLATE.md, verify
it with tools/verify-report.py, and present that file. State clearly
anything you could not verify.
```

## 2. Trang mới / trải nghiệm mới (Tiếng Việt)

```text
Làm [loại trang/trải nghiệm] cho [sản phẩm/đối tượng] để họ có thể
[việc chính]. Sự thật/tài sản đã có: [nguồn/file]. Ràng buộc:
[brand, stack, nội dung, accessibility, thời hạn]. Điều còn chưa rõ:
[liệt kê]. Phần được tự do sáng tạo: [phạm vi].

Dùng design-intelligence + frontend-design-pro, sau đó chỉ nạp các
skill chuyên biệt cần thiết. Nhận diện stack thật và giữ hành vi đang
hoạt động. Trước khi code: xác minh sự thật sản phẩm, lập luồng
câu hỏi → nội dung → hành động → trạng thái, điền
`docs/DESIGN-BRIEF-TEMPLATE.md` cùng brief 16 mục. Chọn hướng thiết kế
riêng cho sản phẩm, nêu chi tiết tạo bản sắc và điều sẽ giữ yên. Không
bịa tính năng, số liệu, lời chứng thực, nguồn ảnh hay UI giả.

Build đúng stack, tối ưu responsive, keyboard và trạng thái tải/rỗng/
lỗi/thành công. Chạy checker nghiêm ngặt, browser thật, keyboard và
luồng chính; xem ảnh desktop/mobile; sửa theo bằng chứng rồi chạy lại.
Kết thúc bằng file `BAO-CAO-<ten>-<ngay>.md`, điền theo template,
chạy `tools/verify-report.py` tới ĐẠT và gửi/present file báo cáo đó.
Nói rõ phần nào chưa kiểm chứng được.
```

## 3. Redesign / cải tiến UI hiện có

```text
Redesign [route/component] to improve [observable user problem].
Preserve: [content, behavior, brand, working components]. Change:
[what the user approved].

Load design-intelligence + frontend-design-pro + design-review +
playwright-visual-check. Detect the stack. Capture the baseline first;
list exact issues and classify each as bug/risk/mismatch/preference.
Write the product-specific brief and direction, then improve in layers:
spacing → color/material → icons/assets → copy → type → layout →
states/details → signature moment → motion. Keep working behavior;
do not redesign just to make it different. Compare before/after at
matched viewports, run strict checker/browser/keyboard tests, fix and
re-test. Send a verified Markdown report with the evidence and open
limitations.
```

## 4. Mobile issue

```text
The [page/flow] fails at [device/width]. Reproduce it first with
viewport [width × height], exact route and steps. Use
mobile-first-design, design-intelligence and playwright-visual-check.
Capture before evidence, identify the root cause, and fix one issue at
a time without hiding content or disabling zoom. Verify at 320, 390,
and an intermediate width where relevant; test keyboard/focus, 44px
controls, 16px inputs, safe areas, overflow and the primary action.
Re-run the same reproduction after each fix. Create and present the
mandatory Markdown report, including what wasn't tested.
```

## 5. Audit / visual QA only (no design changes)

```text
Audit [route/file] without changing the UI. Use
design-intelligence, design-review, content-honesty and
playwright-visual-check. Detect the stack; capture desktop/mobile
screenshots and inspect them. List each finding with selector/route,
viewport, evidence, severity (bug/risk/mismatch/preference), and a
minimal proposed correction. Run available static/browser/keyboard
checks. Don't invent results; label unavailable checks as unverified.
Deliver an MD audit report and present it to me. Do not apply fixes.
```

## 6. Copy/content pass

```text
Improve the copy in [file/flow] for [audience/job]. Keep factual
claims, names, dates, quantities and intent unchanged; flag any claim
whose source is missing instead of rewriting it as fact. Use humanizer,
human-copywriting, content-honesty and design-intelligence. Maintain
one consistent action vocabulary; CTA describes its result; errors
explain recovery. Include a source/fact ledger and create the mandatory
Markdown report file after the web change.
```

## 7. Interaction/motion change

```text
Add or fix [interaction] on [route]. Reproduce current behavior first.
Use motion-and-interaction, accessibility-first, design-intelligence
and the existing stack. For each motion state, record trigger,
property, duration/easing, interruption, reduced-motion alternative,
and why it helps. Cover pointer, keyboard, touch, pending/success/error
states; no hover-only control. Test real browser at desktop and mobile,
inspect screenshots, fix warnings/errors and re-run. Send the verified
Markdown report with measurements and limitations.
```

## 8. Report generation/verifier task

```text
Use mandatory-report. Generate a scaffold using
`python3 tools/generate-report.py <page> --name <slug>`, fill every
section with real tool output, include author declaration and the
page hash, then run `python3 tools/verify-report.py <page> <report>`.
Fix false claims or page issues until the report verdict is ĐẠT.
Do not claim the verifier authenticates identity or screenshot pixels.
Present the report file to the user.
```
