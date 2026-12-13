# Hướng dẫn thiết lập môi trường

## Yêu cầu

- Docker Desktop trên Windows
- Docker Compose
- `curl.exe` hoặc trình duyệt

Mục tiêu là chỉ bind dịch vụ tới loopback.

## Build và chạy

Từ thư mục `purell-ctf-project`:

```powershell
docker compose -f environment\docker-compose.yml build
docker compose -f environment\docker-compose.yml up -d
```

Sau đó truy cập:

- `http://127.0.0.1:3000/`
- `http://127.0.0.1:3000/level/start`

## Kiểm tra

```powershell
curl.exe -i http://127.0.0.1:3000/
docker compose -f environment\docker-compose.yml ps
docker compose -f environment\docker-compose.yml logs
```

## Dừng và reset

```powershell
docker compose -f environment\docker-compose.yml down
docker compose -f environment\docker-compose.yml up -d --build
```

Lệnh này không xóa volume bên ngoài project. Challenge không yêu cầu volume dữ liệu.
