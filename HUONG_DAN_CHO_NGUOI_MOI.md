# Hướng dẫn đọc project Purell dành cho người mới

Tài liệu này giải thích project bằng ngôn ngữ đơn giản. Bạn không cần hiểu Web Exploitation trước; chỉ cần làm theo thứ tự bên dưới.

## 1. Project làm gì?

Project nghiên cứu challenge **Purell** của LA CTF 2025.

Challenge có một trang web dùng JavaScript và Node.js:

1. Người dùng nhập HTML.
2. Server đưa HTML vào một số quy tắc lọc.
3. HTML sau lọc được hiển thị lại trong trang.
4. Mỗi level có một chuỗi bí mật chỉ dành cho admin bot.
5. Nhiệm vụ là kiểm tra liệu quy tắc lọc có thực sự chặn được mã JavaScript hay không.

Project không tấn công Internet. Chỉ chạy trên máy này, qua các địa chỉ:

- Phiên bản gốc: `http://127.0.0.1:3000`
- Phiên bản đã vá: `http://127.0.0.1:3001`

`127.0.0.1` có nghĩa là chỉ máy local mới truy cập được.

## 2. Yêu cầu mà project phải hoàn thành

Theo [agent.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/agent.md), project cần:

- Tải source chính thức của challenge.
- Không sửa source gốc.
- Đọc tài liệu/writeup và đối chiếu với source.
- Chạy challenge bằng Docker trên môi trường local.
- Phân tích từng level filter.
- Viết test case có thể chạy lại.
- Lưu request, response, terminal log và ảnh.
- Tạo một bản vá bằng HTML parser/allowlist.
- Chạy regression test để xem bản vá có chặn input độc hại không.
- Viết báo cáo và checklist.

Project đã hoàn thành các phần có thể kiểm chứng local.

## 3. Những thuật ngữ cơ bản

### XSS

XSS là lỗ hổng cho phép mã JavaScript không được mong muốn chạy trong trang web.

Ví dụ:

```html
<script>window.__purell_marker=1</script>
```

Nếu trang chạy đoạn mã trên, JavaScript đã thực thi.

### Sanitizer

Sanitizer là quy tắc làm sạch HTML trước khi đưa HTML vào trang.

Trong project gốc, sanitizer chủ yếu dùng:

- `includes()` để tìm chuỗi;
- `replaceAll()` để xóa chuỗi;
- regex để xóa dấu cách hoặc dấu ngoặc.

Đây là blacklist theo chuỗi, chưa phân tích HTML theo DOM.

### Allowlist

Allowlist là danh sách những phần được phép.

Trong bản vá, chỉ các thẻ như `strong`, `span`, `p`, `div` và thuộc tính `class` cần thiết được giữ lại. Script, `onerror`, `onload`, SVG và `img` không nằm trong danh sách.

### CSP

CSP là viết tắt của Content Security Policy. Nó bảo trang web không cho phép script và một số tài nguyên không mong muốn.

Bản vá dùng CSP như lớp bảo vệ thứ hai. Nó không thay thế sanitizer.

### Admin bot

Admin bot mô phỏng một người dùng mang cookie admin truy cập challenge.

Trong Playwright local, project đặt cookie `adminpw` trực tiếp để mô phỏng admin cho từng level. Không kết nối tới admin bot public ngoài Internet.

## 4. Những gì bạn đã làm

### 4.1. Tải và giữ source gốc

Bản source chính thức được lưu tại:

[challenge/original/](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/challenge/original)

Các file quan trọng:

- `app.js`: code Express, danh sách level, filter và kiểm tra token.
- `site/level.html`: template hiển thị trang level.
- `Dockerfile`: cách build ứng dụng.
- `package.json`: danh sách dependency.
- `payloads.txt`: payload trong source chính thức.

Source gốc không được sửa trực tiếp.

### 4.2. Chạy phiên bản gốc

Project đã build và khởi động phiên bản gốc bằng Docker tại:

`http://127.0.0.1:3000`

Docker compose có cấu hình bind cổng local. Kết quả là:

- Root page phản hồi HTTP 200.
- Trang level hoạt động.
- Hai container chạy trong môi trường local.

### 4.3. Phân tích các level

Phần phân tích nằm trong:

[research/source-analysis.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/research/source-analysis.md)

[research/vulnerability-analysis.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/research/vulnerability-analysis.md)

Project xác định được 7 level:

| Level | Quy tắc lọc |
|---|---|
| 0 | Không lọc |
| 1 | Chặn từ `script` và input dài hơn 150 ký tự |
| 2 | Chặn `script`, `on` và input dài hơn 150 ký tự |
| 3 | Lowercase, sau đó xóa `script` và `on` |
| 4 | Làm như level 3, đồng thời xóa `>` |
| 5 | Làm như level 4, đồng thời xóa whitespace |
| 6 | Làm như level 5, đồng thời xóa dấu ngoặc |

### 4.4. Đối chiếu writeup

Writeup đã được thêm trực tiếp trong mục 2 của `agent.md`.

Đối chiếu chi tiết nằm trong:

[research/writeup-comparison.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/research/writeup-comparison.md)

Project không sao chép nguyên văn writeup. Payload exfiltration tới `evil.com` hoặc `picsum.photos` không được chạy. Thay vào đó, Playwright dùng:

- Marker như `window.__purell_marker=3`;
- SVG hoặc GIF data URI cục bộ;
- Cookie admin local;
- Không gửi dữ liệu ra ngoài.

Kết quả đối chiếu:

- Level 0: `<script>` thực thi thành công.
- Level 1: thẻ `<SCRIPT>` vượt filter case-sensitive.
- Level 2: `<SCRIPT>` vượt cả kiểm tra `script` và `on`.
- Level 3: mutation tạo lại thẻ `<script>` và marker = 3.
- Level 4: `oonnload` tạo lại `onload` và marker = 4.
- Level 5: dấu `/` thay khoảng trắng và marker = 5.
- Level 6: tagged template cùng `eval.call` và marker = 6.

### 4.5. Kiểm tra token

Source gốc được tìm thấy có 7 token thật. Script [verify_flags.py](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/experiments/scripts/verify_flags.py) gửi từng token tới `/flag` và ghi kết quả.

Kết quả nằm trong:

[experiments/results/flag-verification.json](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/experiments/results/flag-verification.json)

Điểm quan trọng:

- 7 token thật đều được server chấp nhận.
- Testing token `purell-token{xss_guru_*}` bị từ chối.
- Các `flagpart` ghép thành flag final trong source.

Flag final chỉ là kết quả được source xác nhận, không phải nội dung bịa đặt:

`lactf{1_4m_z3_b3s7_x40ss_h4nd_g34m_4cr0ss_411_t1m3_4nd_z_un1v3rs3_1nf3c71ng_3v34y_1}`

### 4.6. Tạo bản vá

Bản vá nằm trong:

[challenge/patched/](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/challenge/patched)

Toàn bộ phần mã sanitizer trong bản vá đã thay cơ chế replace string bằng `sanitize-html`, với allowlist:

- Cho phép: `b`, `i`, `em`, `strong`, `span`, `p`, `br`, `div`.
- Cho phép thuộc tính `class` cho `span` và `div`.
- Loại script, `onerror`, `onload`, SVG, img và URL.
- Thêm CSP vào template.

Giải thích ngắn:

- Phiên bản gốc tin tưởng chuỗi text.
- Phiên bản vá phân tích HTML thành cấu trúc, rồi chỉ giữ phần được phép.

## 5. Cách chạy project

Mở PowerShell trong thư mục project:

```powershell
cd "C:\UET\an toàn và an ninh mạng\btl\purell-ctf-project"
```

Khởi động cả hai phiên bản:

```powershell
docker compose -f environment\docker-compose.yml up -d --build
```

Kiểm tra container:

```powershell
docker compose -f environment\docker-compose.yml ps
```

Mở trình duyệt:

- Gốc: `http://127.0.0.1:3000`
- Vá: `http://127.0.0.1:3001`

Chạy test HTTP gốc:

```powershell
python experiments\scripts\run_tests.py
```

Chạy test kiểm tra 7 token:

```powershell
python experiments\scripts\verify_flags.py
```

Chạy regression test của bản vá:

```powershell
python defense\regression-tests\test-patched.py
```

Dừng project:

```powershell
docker compose -f environment\docker-compose.yml down
```

Reset và chạy lại:

```powershell
docker compose -f environment\docker-compose.yml down
docker compose -f environment\docker-compose.yml up -d --build
```

## 6. Cách đọc kết quả

### 6.1. Test gốc

Đọc:

[experiments/results/test-results.json](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/experiments/results/test-results.json)

Mỗi object là một test case:

- `http_status: 200`: request được server trả lại.
- `nuh_uh: true`: server từ chối payload.
- `marker_present: true`: marker xuất hiện trong response.
- `passed: true`: request đã chạy không lỗi.

`passed: true` không nhất thiết nghĩa là lỗ hổng thành công ở tất cả level. Ở Level 0–6, kết quả browser mới quyết định payload thực thi hay không.

### 6.2. Test Playwright

Playwright là công cụ mở trình duyệt thật.

Đọc:

[evidence/terminal-logs/writeup-browser-results.json](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/evidence/terminal-logs/writeup-browser-results.json)

Các giá trị quan trọng:

- `marker`: JavaScript chạy và ghi giá trị.
- `flag`: token thật hiển thị khi có cookie admin.
- `htmlOutput`: HTML còn lại sau filter.
- `passed`: kết quả được ghi nhận.

### 6.3. Bằng chứng ảnh

Thư mục ảnh:

[evidence/screenshots/](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/evidence/screenshots)

Ảnh chính:

- `EV-001-level-start.png`: Level 0.
- `EV-003-level3.png`: Level 3.
- `EV-006-level6.png`: Level 6.

Bản kê đầy đủ tên ảnh và mục đích:

[evidence/EVIDENCE-MANIFEST.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/evidence/EVIDENCE-MANIFEST.md)

### 6.4. Kết quả regression bản vá

Đọc:

[defense/regression-tests/results.txt](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/defense/regression-tests/results.txt)

Nếu mọi object có `"passed": true`, test thành công.

Các trường hợp đã test:

- `<script>`;
- `onerror`;
- `<svg onload>`;
- mutation-script;
- thẻ `strong` hợp lệ.

Kết quả mong đợi:

- 4 payload độc hại bị loại.
- `<strong>safe</strong>` vẫn hoạt động.

Lưu ý: pass regression không chứng minh sanitizer an toàn tuyệt đối. Chỉ chứng minh các payload đã test không còn qua bộ lọc ở cấu hình hiện tại.

### 6.5. Bằng chứng Docker

Đọc:

- [evidence/terminal-logs/rerun-docker-ps.txt](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/evidence/terminal-logs/rerun-docker-ps.txt)
- [evidence/terminal-logs/docker-logs.txt](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/evidence/terminal-logs/docker-logs.txt)

Hai dòng quan trọng:

- Container gốc bind `127.0.0.1:3000`.
- Container vá bind `127.0.0.1:3001`.

### 6.6. Checklist cuối

Đọc:

[FINAL_CHECKLIST.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/FINAL_CHECKLIST.md)

Một mục `[x]` nghĩa là đã có bằng chứng hoặc đã thực hiện. Nội dung đã đánh dấu hoàn thành dựa trên Docker, test, report và evidence hiện có.

## 7. Thứ tự đọc project hợp lý

Nếu bạn chỉ có 15–30 phút, đọc theo thứ tự:

1. Tài liệu này.
2. [README.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/README.md)
3. [research/challenge-overview.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/research/challenge-overview.md)
4. [research/source-analysis.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/research/source-analysis.md)
5. [research/writeup-comparison.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/research/writeup-comparison.md)
6. [experiments/results/test-results.json](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/experiments/results/test-results.json)
7. [evidence/EVIDENCE-MANIFEST.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/evidence/EVIDENCE-MANIFEST.md)
8. [defense/remediation.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/defense/remediation.md)
9. [report/report.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/report/report.md)
10. [FINAL_CHECKLIST.md](/C:/UET/an%20to%C3%A0n%20v%C3%A0%20an%20ninh%20m%E1%BA%A1ng/btl/purell-ctf-project/FINAL_CHECKLIST.md)

## 8. Kết luận ngắn gọn

Project chứng minh rằng:

1. Quét chuỗi bằng `includes()` và `replaceAll()` không làm HTML an toàn.
2. HTML có thể thay đổi nhiều lần trước khi trình duyệt parse.
3. Browser, không chỉ server filter, quyết định markup nào thực thi.
4. Parser + allowlist an toàn và dễ kiểm tra hơn blacklist chuỗi.
5. CSP là lớp bảo vệ bổ sung, không thay thế sanitizer.

Không có bằng chứng nào được tạo giả. Kết quả browser, Docker và `/flag` đều từ môi trường local; payload exfiltration ngoài không được chạy.
