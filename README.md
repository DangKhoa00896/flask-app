# flask-app (Python Flask + Redis, chạy bằng Docker)

## Khởi tạo môi trường (thành viên)
```bash
git clone https://github.com/DangKhoa00896/flask-app.git
cd flask-app
docker compose up -d --build
```
Mở trình duyệt: http://localhost:5000 (F5 để thấy số lần truy cập tăng)

## Lệnh thường dùng
| Việc | Lệnh |
|---|---|
| Bật | `docker compose up -d` |
| Tắt | `docker compose down` |
| Xem log | `docker compose logs -f web` |
| Cài thêm thư viện | thêm vào `requirements.txt` rồi `docker compose up -d --build` |
