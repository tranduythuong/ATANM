# Ghi chú Docker

- Docker được chạy trong Docker Desktop trên Windows.
- Source build nằm trong `challenge/original/`.
- Ứng dụng Node.js lắng nghe cổng 3000 trong container.
- Compose chỉ publish `127.0.0.1:3000:3000`.
- Không thêm volume bind hoặc network public.
- Không dùng image remote làm dependency ngoài Dockerfile chính thức trừ base image Node.js.
