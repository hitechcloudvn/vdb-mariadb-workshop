> [English](README.md) | **Tiếng Việt**

# Lab 6 — Sao lưu và khôi phục theo thời điểm (PITR) cơ bản

**Mục tiêu:** tạo bản sao lưu nhất quán, vượt qua một lệnh `DELETE` nhầm và khôi phục dữ liệu về
đúng thời điểm ngay trước sự cố bằng binary log.

**Thời lượng:** 45 phút · **Máy chủ:** main (binary log đã bật trong `compose.yaml`)

## Các bước

1. Nạp dữ liệu (100 bút toán): `python labs/lablib.py seed labs/06-backup-pitr`
2. Tạo bản sao lưu logic đầy đủ có ghi lại toạ độ binlog:
   `docker exec -e MYSQL_PWD=… mdbw-db sh -c 'mariadb-dump -uroot --single-transaction --master-data=2 --databases ledger > /tmp/ledger-full.sql'`
3. Chạy [incident.sql](incident.sql): thêm 20 bút toán, rồi một lệnh `DELETE` thiếu `WHERE`.
4. Tìm điểm bắt đầu sự cố: `SHOW BINLOG EVENTS IN '<file>' FROM <pos>` → sự kiện `Gtid` ngay trước
   `Delete_rows`.
5. Khôi phục bản dump, rồi phát lại binlog từ vị trí sao lưu tới (không bao gồm) sự cố:
   `mariadb-binlog --database=ledger --start-position=… --stop-position=… <file> | mariadb`
6. Kiểm tra: `labs/06-backup-pitr/check.sh` — phải có lại đủ 120 bút toán.

## Thảo luận

* Chỉ có bản dump thì mất hết dữ liệu ghi sau thời điểm dump; binlog lấp khoảng trống đó.
* `mariadb-backup` (sao lưu vật lý) nhanh hơn với dữ liệu lớn; ý tưởng PITR vẫn như vậy.
* Hãy tập khôi phục thường xuyên — bản sao lưu chưa từng thử khôi phục chỉ là một niềm hy vọng.
* Trên vDB MariaDB, HiTechCloud lo việc sao lưu với thời gian lưu giữ 7 ngày (miễn phí), 14 hoặc
  30 ngày, chọn trong cổng khách hàng.

Lời giải tham khảo: [solution/solve.py](solution/solve.py).
