# Báo cáo — <Tên trang> — <YYYY-MM-DD>

> Template bắt buộc sau mỗi web. Copy file này, điền mọi mục.
> Mục trống = báo cáo fail. Số liệu phải dán từ output thật,
> không viết từ trí nhớ. Xem `skills/mandatory-report/SKILL.md`.

## 1. Tổng quan & provenance

- Trang: <tên file HTML, đường dẫn>
- Việc đã làm: <xây mới / redesign / sửa gì, cho ai, mục tiêu gì>
- File thay đổi: <liệt kê>
- Concept / brief: <concept đã chọn, link brief nếu có>
- Người/agent thực hiện: <tên người hoặc agent; không được để trống>
- Công cụ / model (nếu biết): <tên, nếu không biết ghi “không khai báo”>
- Repo + commit (nếu có): <URL + hash, hoặc “không có”>
- SHA-256 của file trang: `<64 ký tự hex — được generate-report.py điền>`

> Provenance ở đây là thông tin khai báo và đối chiếu hash, không phải
> chữ ký mật mã xác nhận danh tính. Không thể chứng minh ai là tác giả
> chỉ từ HTML/Markdown; muốn xác thực người ký cần chữ ký số ngoài tool.

## 2. Reproduced / Tái hiện

- Lệnh / trang / thao tác: `<lệnh chính xác>`
- Kết quả thực tế: <output, lỗi, hoặc ảnh chụp mô tả>

## 3. Measured / Đo lường

- Checker (`python3 tools/check.py <trang>`):

  ```text
  <dán output thật — phải 0 FAIL, 0 WARN>
  ```

- Playwright screenshots: <1440×900 và 390×844 — đã xem / chưa xem (ghi rõ)
- Đo lường khác (nếu có): <timing, Lighthouse, số đo>

## 4. Fixed / Đã sửa

| # | Warning / Error phát hiện | Cách sửa | Kiểm tra lại |
|---|---------------------------|----------|--------------|
| 1 | <mô tả> | <thay đổi cụ thể> | <output sau sửa> |
| 2 | … | … | … |

## 5. Re-verified / Kiểm tra lại

- Chạy lại đúng mục 2: `<lệnh>`
- Kết quả: <output thật, phải pass>

## 6. Not verified / Chưa kiểm tra

- <việc chưa kiểm tra được + lý do cụ thể>
- (Không được để trống. Không kiểm tra được gì thì ghi rõ.)

## 7. Files & links

- Trang: `<đường dẫn file>`
- Báo cáo này: `<tên file báo cáo>`
- Repo / commit (nếu đã push): <link + commit hash>

## 8. Cách tự kiểm chứng

```bash
python3 tools/check.py <trang>          # phải 0 FAIL, 0 WARN
python3 tools/verify-report.py <trang> <báo-cáo-này.md>  # phải ĐẠT
node examples/playwright-check.mjs http://localhost:8000/<trang>
# Mở screenshots/desktop-1440.png và screenshots/mobile-390.png để xem
```
