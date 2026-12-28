> [English](README.md) | **Tiếng Việt**

# Lab 5 — Chuẩn bị mở rộng: bản sao đọc, connection pool, HA

**Mục tiêu:** chạy một bản sao đọc (read replica) dùng GTID trên máy, hiểu ứng dụng cần thay đổi gì,
và đối chiếu với các tuỳ chọn sẵn sàng cao của vDB MariaDB.

**Thời lượng:** 45 phút · **Máy chủ:** main (primary, `3306`) + replica (`3307`):
`docker compose --profile lab5 up -d --wait`

## Các bước

1. Nạp dữ liệu vào primary: `python labs/lablib.py seed labs/05-scale-replicas`
2. Trên **primary**, tạo `repl@'%'` có quyền `REPLICATION SLAVE` (mật khẩu `LAB_REPL_PASSWORD`).
3. Trên **replica**, trỏ về primary bằng GTID và khởi động:
   `CHANGE MASTER TO MASTER_HOST='primary', MASTER_USER='repl', MASTER_PASSWORD='…', MASTER_USE_GTID=slave_pos; START SLAVE;`
4. Xem `SHOW SLAVE STATUS\G` (hai luồng đều `Yes`), ghi trên primary, đọc trên replica.
5. Kiểm tra: `labs/05-scale-replicas/check.sh`

## Ứng dụng cần thay đổi gì

* **Tách đọc/ghi:** lệnh ghi và các lần đọc cần thấy ngay dữ liệu vừa ghi đi về primary; báo cáo và
  tìm kiếm có thể đọc từ replica (sao chép là bất đồng bộ — có độ trễ nhỏ).
* **Connection pool:** mỗi tiến trình giữ một pool nhỏ (ví dụ 5–20 kết nối), đặt timeout kết nối và
  truy vấn, thử lại các thao tác idempotent khi gặp lỗi chuyển đổi dự phòng (mất kết nối, read-only).
  Ví dụ cho nhiều ngôn ngữ: [vdb-mariadb-snippets](https://github.com/hitechcloudvn/vdb-mariadb-snippets).
* **Replica chỉ đọc:** `read_only=ON` tránh ghi nhầm vào replica.

## Tuỳ chọn của vDB MariaDB (được quản lý sẵn)

Sẵn sàng cao: *Single node*, *Primary + 1 Replica (tự động chuyển đổi dự phòng)* hoặc *Cluster 3 node*;
có thể thêm *read replica*; kết nối VPC riêng; nâng cấp CPU/RAM/dung lượng độc lập. Chọn khi đặt mua
trong cổng khách hàng <https://my.hitechcloud.vn> (xem giá hiện hành trên
[trang sản phẩm](https://hitechcloud.vn/vdb-mariadb/)).

Lời giải tham khảo: [solution/](solution/).
