# Đối chiếu writeup

## Tài liệu bắt buộc

1. Official source: `https://github.com/uclaacm/lactf-archive/tree/main/2025/web/purell`
2. HackMD: `https://hackmd.io/xZ8oUnhtR8Cm-zhLZgsOjA`
3. Securani: `https://securani.com/writeups/LA_CTF_2025/purell.html`
4. CTFtime: `https://ctftime.org/task/29987`

## Kết quả truy cập

- Source chính thức đã tải và kiểm tra.
- CTFtime xác nhận challenge `purell`, 316 điểm và có writeup QnQSec.
- HackMD không thể truy cập từ môi trường hiện tại do kết nối tới máy chủ bị chặn; không thu thập nội dung.
- Securani trả trang GitHub Pages “Page not found”; URL đã có thể xác minh là không còn tồn tại.

Nội dung writeup được bổ sung trực tiếp vào mục 2 của `agent.md` đã được xem và đối chiếu. Không phát hiện webhook hay credential trong nội dung writeup được sử dụng trong thực nghiệm; payload có URL evil.com/picsum được thay bằng marker cục bộ và data URI SVG local.

## Đối chiếu từng level

| Level | Nhận định trong writeup | Kiểm tra source | Kiểm tra thực tế |
|---|---|---|---|
| 0 | Không lọc và `<script>` thực thi | `(html) => html`, không encode | Reproduced: marker bằng token thật với cookie admin |
| 1 | `<SCRIPT>` vượt `includes('script')` | Filter so khớp case-sensitive | Reproduced: browser render `<script>` và marker bằng token thật |
| 2 | `<SCRIPT>` đồng thời vượt `on` và `script` | Filter không hợp chuẩn HTML/case-insensitive | Reproduced: marker bằng token thật |
| 3 | Mutation `<scrionpt>` tạo `<script>`; dùng eval/a | ReplaceAll một lần sau lowercase | Reproduced: marker = 3 bằng URL `&a=window.__purell_marker=3` |
| 4 | `oonnload` và `<img>` không đóng `>` | Lowercase rồi xóa script/on và `>` | Reproduced: marker = 4; src thay bằng SVG data URI local |
| 5 | Slash phân tách tag/attribute | Loại whitespace bằng `\s` | Reproduced: marker = 5 bằng `/` thay khoảng trắng |
| 6 | Tag function và `eval.call` loại bỏ ngoặc | Loại dấu `(` `)` sau lower/replace/`>`/whitespace | Reproduced: marker = 6 bằng template tag call |

## Nhận định cần điều chỉnh

- Writeup Level 3 mô tả mutation từ `<scrionpt>` sang `<script>` đúng với source.
- Cụm uppercase Level 1/2 đúng nhưng không phải cơ chế duy nhất.
- Payload Level 4–6 phụ thuộc event load và URL encoding; kết quả browser được xác nhận bằng data URI local thay vì picsum/evil.com.
- Việc gửi body sang evil.com trong writeup chỉ được ghi chú, không thực thi.

## Các nhận định có thể đối chiếu trực tiếp bằng source

| Nhận định | Xác minh ban đầu từ source |
|---|---|
| Chuỗi 7 level filter | Chính xác; danh sách trong `app.js` |
| Level 1 không lọc | Chính xác |
| Level 2 từ chối `script` và độ dài | Chính xác |
| Level 3 thêm từ chối chuỗi `on` | Chính xác |
| Level 4 xóa chuỗi `script` và `on` sau khi lowercase | Chính xác |
| Level 5 xóa thêm `>` | Chính xác |
| Level 6 xóa whitespace | Chính xác |
| Level 7 xóa dấu ngoặc | Chính xác |
| Admin bot cookie riêng cho từng level | Chính xác; cookie được kiểm tra theo level |
| Sai cookie level làm cookie bị clear | Chính xác; nhánh request sai cookie gọi `clearCookie("adminpw")` |

## Ranh giới bằng chứng

Không suy ra từ source rằng một payload cụ thể chắc chắn thực thi trong trình duyệt ngoài việc kiểm chứng bằng môi trường local. Không ghi payload hoặc kết quả exploit như đã thành công khi chưa có test case và bằng chứng chạy thực tế.
