> [English](README.md) | **Tiếng Việt**

# Lab 3 — Tìm truy vấn chậm và tối ưu chỉ mục

**Mục tiêu:** làm cho hai truy vấn trong [queries.sql](queries.sql) dùng chỉ mục — Q1 không còn
filesort — và chỉ thêm tối đa ba chỉ mục phụ cho `perf.orders`.

**Thời lượng:** 40 phút · **Máy chủ:** main

## Các bước

1. Nạp dữ liệu (50.000 đơn hàng, chưa có chỉ mục phụ): `python labs/lablib.py seed labs/03-slow-queries`
2. Chạy hai truy vấn vài lần rồi xem kế hoạch thực thi: `EXPLAIN FORMAT=JSON <truy vấn>` — chú ý
   `access_type: ALL` và `filesort`.
3. Tuỳ chọn: tạo báo cáo bằng
   [vdb-mariadb-slow-query-advisor](https://github.com/hitechcloudvn/vdb-mariadb-slow-query-advisor)
   (`vdb-sqa --schema perf`), hoặc nhờ agent (qua tài khoản MCP chỉ đọc ở lab 1) giải thích kế hoạch.
4. Thêm chỉ mục. Quy tắc nhanh: cột so sánh bằng trước, sau đó là cột ORDER BY (hoặc một cột khoảng).
5. Kiểm tra: `labs/03-slow-queries/check.sh`

## Thảo luận

* Vì sao `(customer_id, status, created_at)` bỏ được filesort của Q1, còn `(created_at, customer_id)`
  thì không?
* Mỗi chỉ mục tốn đĩa, bộ nhớ và thời gian ghi — vì vậy bộ kiểm tra giới hạn số lượng.
* Trên vDB MariaDB, hãy thử thay đổi chỉ mục trên bản sao đọc hoặc bản staging trước; dịch vụ DBA
  tuỳ chọn có thể hỗ trợ tối ưu truy vấn.

Lời giải tham khảo: [solution/solution.sql](solution/solution.sql).
