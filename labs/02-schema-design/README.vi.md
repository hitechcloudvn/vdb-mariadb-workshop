> [English](README.md) | **Tiếng Việt**

# Lab 2 — Thiết kế lược đồ cùng agent

**Mục tiêu:** thiết kế lược đồ thương mại điện tử nhỏ cho thị trường Việt Nam với sự hỗ trợ của
agent, rồi kiểm chứng kết quả — bộ kiểm tra quyết định, không phải agent.

**Thời lượng:** 40 phút · **Máy chủ:** main

## Đặc tả (đưa cho agent)

Cơ sở dữ liệu `shopvn` gồm các bảng `customers`, `products`, `orders`, `order_items`:

* mọi bảng dùng InnoDB và có khoá chính;
* `customers.email` duy nhất; `customers.full_name` và `products.name` dùng
  `utf8mb4_uca1400_vietnamese_ai_ci` để `nguyen van an` tìm ra `Nguyễn Văn An`;
* cột tiền (tên có chứa `price`) dùng kiểu chính xác (`DECIMAL` hoặc số nguyên VND), không dùng `FLOAT`;
* khoá ngoại `orders.customer_id → customers`, `order_items.order_id → orders`,
  `order_items.product_id → products`;
* `order_items.quantity` phải lớn hơn 0 (ràng buộc CHECK).

## Các bước

1. Nạp dữ liệu: `python labs/lablib.py seed labs/02-schema-design`
2. Đưa đặc tả cho agent. Yêu cầu agent *đề xuất* DDL trước; cùng nhau xem lại: collation, kiểu dữ
   liệu, chỉ mục cho khoá ngoại, hành vi `ON DELETE`.
3. Áp dụng DDL bằng tài khoản có quyền sửa `shopvn` (không phải tài khoản chỉ đọc `mcp_reader`).
4. Kiểm tra: `labs/02-schema-design/check.sh`

## Thảo luận

* `utf8mb4_uca1400_vietnamese_ai_ci` có từ MariaDB 10.10 (10.11, 11.4 và 11.8 đều dùng được).
* `_ai_ci` = không phân biệt dấu và hoa thường: tốt cho tìm kiếm, nhưng hãy cân nhắc cột nào cần so
  khớp chính xác (mã, e-mail — dùng `_bin` nếu cần).

Lời giải tham khảo: [solution/solution.sql](solution/solution.sql).
