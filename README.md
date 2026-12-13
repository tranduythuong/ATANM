# Purell CTF Local Research Project

## Tài liệu cho người chưa biết project

Đọc [HUONG_DAN_CHO_NGUOI_MOI.md](HUONG_DAN_CHO_NGUOI_MOI.md) trước. Tài liệu này giải thích project làm gì, đã thực hiện những phần nào, cách chạy và cách đọc từng loại kết quả.

## Mục tiêu

Tái lập, phân tích và xây dựng cơ chế phòng thủ cho challenge LA CTF 2025 – Purell trong môi trường local. Project không nhắm tới hệ thống bên ngoài và không gửi dữ liệu tới webhook thứ ba.

## Nội dung đã hoàn thành

### Phase 1 – Xác minh challenge

- Source chính thức đã tải vào `challenge/original/`.
- Source commit đã xác minh: `3379d4a7b36680764a34e7dc817cc3c94c244764`.
- Công nghệ, kiến trúc và các level filter đã được ghi nhận.
- Trạng thái truy cập hai writeup đã được ghi trong `research/writeup-comparison.md`.

## Cấu trúc

- `challenge/original/`: bản sao source chính thức.
- `challenge/patched/`: bản sửa sau này.
- `research/`: phân tích source và tài liệu tham chiếu.
- `environment/`: hướng dẫn Docker và phiên bản.
- `experiments/`: test case, script, kết quả và log.
- `defense/`: bản vá, regression tests.
- `evidence/`: bằng chứng request, response, terminal và ảnh.
- `diagrams/`: sơ đồ.
- `report/`: báo cáo và tài liệu tham khảo.

## Trạng thái source

Source gốc nằm trong `challenge/original/` và không được chỉnh sửa trực tiếp. Mọi thử nghiệm phòng thủ phải được đặt trong `challenge/patched/` hoặc `defense/patched-implementation/`.

## Trạng thái thực thi

- Container gốc đang chạy qua `127.0.0.1:3000`.
- Container phòng thủ đang chạy qua `127.0.0.1:3001`.
- Test HTTP đã chạy thành công cho 7 test case.
- Browser test đã xác nhận event handler thực thi marker cục bộ ở level start.
- 5 regression test bản vá đều pass.
- Nội dung writeup đã được bổ sung trong `agent.md` và đối chiếu từng level trong `research/writeup-comparison.md`.

## Ranh giới an toàn

- Chỉ chạy trên loopback hoặc Docker network riêng.
- Không cấu hình webhook bên ngoài.
- Không sử dụng credential thật.
- Không dán payload của source chứa webhook bên thứ ba vào request trong quá trình thực nghiệm.
