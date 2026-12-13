# Phân tích source code

## Kiến trúc ứng dụng

Ứng dụng là Express server đơn giản:

1. `cookie-parser` đọc cookie `adminpw`.
2. Express static serve thư mục `site`.
3. Endpoint `/level/:levelid` tìm level trong `lmap`.
4. Request query `html` được lấy hoặc mặc định chuỗi rỗng.
5. Hàm sanitizer của level được thực thi.
6. Template `site/level.html` được thay placeholder và trả về.

## Endpoint

### `/level/:levelid`

- Level không tồn tại: redirect `/level/start`.
- Nếu request có cookie adminpw khác cookie của level: xóa cookie.
- Nếu cookie đúng: hiển thị token thật của level.
- Nếu cookie sai hoặc thiếu: hiển thị testing token `purell-token{xss_guru_n}`.
- HTML đã sanitize được chèn trực tiếp vào `<div class="html">`.

### `/flag`

- Token chứa `xss_guru` bị từ chối.
- Token khớp level: trả trang chuyển đến level kế tiếp và phần ghép của flag.
- Token không khớp: trả `Incorrect token`.

## Lỗ hổng gốc

HTML được chèn mà không encode trong template. Các filter dựa trên chuỗi và blacklist, không phân tích cây DOM. Vì vậy hiệu lực phụ thuộc chính xác vào mẫu chuỗi bị tìm và chuỗi thay thế; không có khái niệm thẻ, thuộc tính, URL scheme hoặc event handler an toàn.

## Filter theo level

- Level 2 và 3 chủ yếu kiểm tra chuỗi blacklist và độ dài; không xử lý parser.
- Level 4 xóa chuỗi sau lowercase: mutation sau thay thế có thể tạo chuỗi mới.
- Level 5 và 6 tiếp tục xóa ký tự trước khi DOM parse.
- Level 7 loại bỏ dấu ngoặc; lọc này vẫn không loại bỏ thuộc tính hoặc token không an toàn trong bối cảnh HTML.

## Điểm tin cậy

Mã tin cậy sai là giả thiết rằng chuỗi sau khi thay thế không còn có thể tạo markup nguy hiểm. Trình duyệt không xử lý chuỗi theo thứ tự blacklist; nó phân tích HTML thành DOM rồi kích hoạt thuộc tính/event phù hợp.

## Cơ chế admin bot

Cookie `adminpw` khác nhau theo từng level. Khi một admin bot bị gửi tới endpoint không khớp cookie, server xóa cookie. Source README ghi nhận đây là nguy cơ làm hỏng luồng khi payload của level gây request phụ tới `/level/x`.
