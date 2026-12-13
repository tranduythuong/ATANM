# Biện pháp khắc phục

## Hướng tiếp cận

Bản vá thay các filter chuỗi cho bảy level bằng `sanitize-html`, một HTML parser dựa trên allowlist. Mỗi request được phân tích thành DOM tương ứng rồi chỉ giữ thẻ và thuộc tính cho phép.

## Thẻ và thuộc tính

Cho phép:

- `b`, `i`, `em`, `strong`, `span`, `p`, `br`, `div`
- thuộc tính `class` trên `span` và `div`

Không cho phép:

- `script`
- event handler
- thẻ `img`, `svg`, `iframe`, `object`
- URL scheme hoặc thuộc tính liên kết

## CSP bổ sung

Template level của bản vá thêm CSP:

- `default-src 'self'`
- `script-src 'none'`
- `object-src 'none'`
- `base-uri 'none'`
- `frame-ancestors 'none'`

CSP là lớp bổ sung, không thay thế sanitizer.

## Hạn chế

Sanitizer không tạo ra tuyên bố an toàn tuyệt đối. Chất lượng bảo vệ phụ thuộc cấu hình allowlist, phiên bản thư viện, ngữ cảnh render và các sink được sử dụng. Tương lai cần test parser fuzzing, cập nhật dependency và kiểm tra DOM/browser.
