# Tổng quan challenge Purell

## Phạm vi

Purell là challenge web exploitation thuộc LA CTF 2025, gồm một chuỗi level kiểm thử khả năng vượt qua các cơ chế lọc HTML. Dữ liệu không ra khỏi môi trường local.

## Công nghệ

- Node.js 22, image `node:22-bookworm-slim`
- Express 4.21.x
- `cookie-parser`
- HTML tĩnh được chèn trực tiếp vào template
- Docker Desktop trên Windows cho môi trường triển khai

## Kiến trúc

Ứng dụng có endpoint:

- `/`: trang giới thiệu.
- `/level/:levelid`: render level và HTML do người dùng truyền bằng query parameter `html`.
- `/flag`: kiểm tra token được gửi và chuyển sang level kế tiếp.

Mỗi level chứa:

- một hàm sanitizer;
- một token chỉ hiển thị khi request mang cookie admin bot đúng;
- một admin password riêng;
- tên và nội dung level.

## Chuỗi level

| Level | Cơ chế lọc |
|---|---|
| start | Không lọc |
| no-scr7pt-owo | Từ chối chuỗi `script` hoặc độ dài trên 150 |
| no-more-xss | Từ chối `script`, `on` hoặc độ dài trên 150 |
| tricky-lil-hacker | Chuyển input thường sang chữ thường, sau đó xóa `script` và `on` |
| sneeki-breeki | Làm trên rồi xóa toàn bộ ký tự `>` |
| spaceless | Làm trên, xóa `>` và toàn bộ whitespace |
| parentheless | Làm trên, xóa `>`, whitespace và dấu ngoặc |
| end | Không trả HTML; level kết thúc |

## Cách kiểm tra flag

Trong môi trường local, mỗi level không có cookie admin sẽ hiển thị testing token dạng `purell-token{xss_guru_n}`. Khi gửi URL chứa payload cho admin bot, bot mang cookie tương ứng của level. Mã XSS phải đọc `.flag` hoặc phần thân trang và gửi về kênh trong môi trường challenge, rồi dùng `/flag` để chuyển level.

Chuỗi phần flag trong source gốc ghép thành:

`lactf{1_4m_z3_b3s7_x40ss_h4nd_g34m_4cr0ss_411_t1m3_4nd_z_un1v3rs3_1nf3c71ng_3v34y_1}`

## Cách khởi chạy dự kiến

Dockerfile ở source gốc copy `package.json`, `package-lock.json`, `app.js` và thư mục `site`, sau đó chạy `node app.js` ở cổng `3000`.

## Trạng thái Phase 1

- Đã tải source chính thức bằng GitHub raw tại commit `3379d4a7b36680764a34e7dc817cc3c94c244764`.
- Đã xác minh Dockerfile, danh sách dependency, endpoint, filter và template.
- Đã kiểm tra README chính thức.
- Đã xác minh `payloads.txt` là tài liệu payload gốc, nhưng không sao chép payload sang webhook bên thứ ba.
- Nội dung writeup được bổ sung vào `agent.md` đã được đọc và đối chiếu từng level.
- Docker Desktop đã khởi động được hai instance local trên cổng 3000 và 3001.
