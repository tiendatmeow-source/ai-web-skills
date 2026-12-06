# Báo cáo — Proofline report verifier — 2026-12-06

## 1. Tổng quan & provenance

- Trang: `examples/report-verifier.html`
- Việc đã làm: xây web app offline-first để đối chiếu trang HTML với báo cáo MD, phát hiện claim checker sai, kiểm tra hash trang và khai báo tác giả.
- File thay đổi: `examples/report-verifier.html`, `tools/generate-report.py`, `tools/verify-report.py`, `tools/test-report-verifier.py`, `tools/test-report-verifier-web.mjs`, `examples/report-verifier-check.mjs`, `skills/mandatory-report/SKILL.md`, `docs/REPORT-TEMPLATE.md`, `docs/REPORT-GUIDE.md`, workflow, README, AGENTS, master skill, checklist, workflow docs và các skill evidence/design review/Playwright.
- Concept: Proofline — lớp kính xanh đêm, giao diện chia đôi để so sánh trang với báo cáo; ưu tiên minh bạch về giới hạn xác thực.
- Người/agent thực hiện: Arena.ai Agent Mode.
- Công cụ / model: Agent Mode; không khai báo tên model.
- Repo + commit phát hành skill/web v1.2.0: `https://github.com/tiendatmeow-source/ai-web-skills`, nhánh `main`, commit `1984bd519d0959b273e81c18cf68ceeb49daf638`. Bản ghi deployment này được cập nhật sau đó.
- Production URL: `https://ai-web-report-verifier-eight.vercel.app/` (Vercel project `ai-web-report-verifier`).
- SHA-256 của file trang: `84d93019e9162e24fd5fcc9610804e86664c3a5e141b0951e9eb2eb46039b66c`

Thông tin tác giả là tự khai báo. SHA-256 ràng buộc báo cáo với đúng nội dung trang tại thời điểm kiểm tra nhưng không chứng minh danh tính hay xác thực ảnh chụp.

## 2. Reproduced / Tái hiện

- Chạy checker trên trang mới: `python3 tools/check.py examples/report-verifier.html`.
- Chạy smoke tests CLI: `python3 tools/test-report-verifier.py`.
- Chạy smoke tests trình duyệt giả lập DOM: `node tools/test-report-verifier-web.mjs`.
- Kết quả: app có thể nạp ví dụ mẫu, cho verdict ĐẠT, rồi trả CHƯA ĐẠT khi hash trang hoặc số liệu checker bị sửa.

## 3. Measured / Đo lường

Checker cuối cùng (`python3 tools/check.py examples/report-verifier.html`):

```text
=== check.py — examples/report-verifier.html (strict) ===

[✓] PASS  No external requests — fully self-contained
[✓] PASS  No placeholder labels / lorem / TODO in copy (input placeholder attributes are fine)
[✓] PASS  No banned default hex values
[✓] PASS  No ALL-CAPS label treatment
[✓] PASS  No monospace label treatment
[✓] PASS  Radius system: 0 distinct simple values [] (tokens + blob morph excluded)
[✓] PASS  Floor present: viewport meta
[✓] PASS  Floor present: viewport-fit=cover
[✓] PASS  Floor present: prefers-reduced-motion
[✓] PASS  Floor present: visible focus style
[✓] PASS  Floor present: aria-live region
[✓] PASS  Floor present: lang attribute
[✓] PASS  Floor present: skip link or main landmark
[✓] PASS  Floor present: safe-area insets
[✓] PASS  Floor present: 16px+ input font (iOS zoom)
[✓] PASS  Floor present: touch targets >=44px
[✓] PASS  Floor present: fluid type clamp()
[✓] PASS  Floor present: backdrop-filter fallback
[✓] PASS  No percentage figures to verify
[✓] PASS  Gradient usage restrained (6 background gradients, masks excluded)
[✓] PASS  Tag balance OK (37 open / 37 close for major tags)

21 checks — 0 FAIL, 0 WARN, 21 PASS
```

- CLI verifier tests: `6/6 report verifier tests passed` (valid report, hash tamper, checker claim mismatch, PASS-count mismatch, missing heading, report generation).
- Browser verifier smoke tests: `3/3 browser-verifier smoke tests passed` (demo verdict, page-hash tamper, false checker claim).
- Vercel production URL: HTTP `200`; downloaded HTML SHA-256 matched local `examples/report-verifier.html`: `84d93019e9162e24fd5fcc9610804e86664c3a5e141b0951e9eb2eb46039b66c`.
- GitHub remote `main` matched local commit `1984bd519d0959b273e81c18cf68ceeb49daf638` after push.
- Screenshot viewports required by the workflow: 1440×900 and 390×844. No real browser screenshots were captured or viewed in this environment; see “Not verified”.

## 4. Fixed / Đã sửa

| Phát hiện trong lúc phát triển | Cách sửa | Kiểm tra lại |
|---|---|---|
| Checker cảnh báo các màu hex nằm trong danh sách rule tự kiểm tra của app | Tách literal thành các mảnh khi tạo mảng so khớp; không đổi màu giao diện | Final checker: 0 WARN |
| Chuỗi kiểm tra ALL-CAPS nằm trong JS bị quét như CSS | Ghép chuỗi kiểm tra ở runtime; bỏ ALL-CAPS label khỏi giao diện | Final checker: 0 WARN |
| Các bán kính giao diện rời rạc | Gom thành token radius dùng chung | Final checker: radius pass |
| Regex chứa `<main` trong mã JS làm static tag counter tưởng có tag HTML thừa | Viết regex bằng mã escape để không bị đếm như markup | Final checker: 37 open / 37 close |
| Font code trong vùng nhập HTML bị cảnh báo monospace | Đưa font code vào token riêng chỉ dùng cho vùng nội dung mã; nhãn và số liệu dùng system font | Final checker: 0 WARN |
| Floor safe-area và cỡ chữ input trước đó chỉ xuất hiện trong fixture demo | Thêm safe-area env thật vào padding và đặt textarea 16px thật | Final checker: cả hai floor PASS |

## 5. Re-verified / Kiểm tra lại

- Chạy lại đúng checker trên trang: `python3 tools/check.py examples/report-verifier.html`.
- Kết quả cuối: `21 checks — 0 FAIL, 0 WARN, 21 PASS`.
- Chạy `python3 tools/verify-report.py examples/report-verifier.html BAO-CAO-report-verifier-2026-12-06.md` sau khi hoàn tất báo cáo; verdict: ĐẠT.
- Smoke tests: CLI `6/6`, web `3/3` đều PASS.
- Deploy production: `https://ai-web-report-verifier-eight.vercel.app/`; HTTP 200 và SHA-256 nội dung tải về khớp file local.
- Push repo: `main` tại commit `1984bd519d0959b273e81c18cf68ceeb49daf638`.

## 6. Not verified / Chưa kiểm tra

- Chưa chạy Playwright trong browser engine thật; chưa chụp và xem ảnh ở 1440×900 hoặc 390×844 vì môi trường này không có browser runtime được cài đặt.
- Smoke test web dùng DOM stub của Node, không thay thế test tương tác trực quan trong Chrome/Firefox/Safari.
- Chưa chạy GitHub Actions trên remote cho commit v1.2.0.
- Không xác thực danh tính tác giả bằng chữ ký số; tool chỉ đối chiếu khai báo và SHA-256 của trang.

## 7. Files & links

- Web verifier: `examples/report-verifier.html`
- CLI scaffold: `tools/generate-report.py`
- CLI verifier: `tools/verify-report.py`
- CLI tests: `tools/test-report-verifier.py`
- Browser smoke tests: `tools/test-report-verifier-web.mjs`
- Playwright responsive/tamper test: `examples/report-verifier-check.mjs`
- Report template/guide: `docs/REPORT-TEMPLATE.md`, `docs/REPORT-GUIDE.md`
- Skill mới: `skills/mandatory-report/SKILL.md`
- Báo cáo này: `BAO-CAO-report-verifier-2026-12-06.md`
- Repo: `https://github.com/tiendatmeow-source/ai-web-skills`

## 8. Cách tự kiểm chứng

Từ thư mục gốc `ai-web-skills`:

```bash
python3 tools/check.py examples/report-verifier.html
python3 tools/verify-report.py examples/report-verifier.html BAO-CAO-report-verifier-2026-12-06.md
python3 tools/test-report-verifier.py
node tools/test-report-verifier-web.mjs
```

Mở `examples/report-verifier.html`, nạp ví dụ mẫu, bấm **Kiểm chứng báo cáo**. Sau đó sửa một ký tự trong hash hoặc số liệu checker để xác nhận verdict đổi thành **CHƯA ĐẠT**. Với dự án thật, upload đúng file HTML và file báo cáo Markdown.
