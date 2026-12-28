> **English** | [Tiếng Việt](README.vi.md)

# Lab 2 — Schema design with an agent

**Goal:** design a small Vietnamese e-commerce schema with the help of an agent, then make sure
the result is correct — the checker, not the agent, decides.

**Time:** 40 minutes · **Server:** main

## Specification (give it to your agent)

Database `shopvn` with tables `customers`, `products`, `orders`, `order_items`:

* every table InnoDB with a primary key;
* `customers.email` unique; `customers.full_name` and `products.name` use
  `utf8mb4_uca1400_vietnamese_ai_ci`: Vietnamese alphabetical order (`Đào` after `Dũng`) and
  tone- and case-insensitive comparison (`NGUYÊN VĂN AN` finds `Nguyễn Văn An`);
* money columns (names containing `price`) are exact types (`DECIMAL` or integer VND), never `FLOAT`;
* foreign keys `orders.customer_id → customers`, `order_items.order_id → orders`,
  `order_items.product_id → products`;
* `order_items.quantity` must be greater than 0 (CHECK constraint).

## Steps

1. Seed: `python labs/lablib.py seed labs/02-schema-design`
2. Prompt the agent with the specification. Ask it to *propose* DDL first; review it together:
   collation, data types, indexes for foreign keys, `ON DELETE` behaviour.
3. Apply the DDL with an account that may change `shopvn` (not the read-only `mcp_reader`).
4. Check: `labs/02-schema-design/check.sh`

## Discussion

* `utf8mb4_uca1400_vietnamese_ai_ci` exists in MariaDB 10.10+ (10.11, 11.4 and 11.8 are fine).
* In the **Vietnamese** collation `ă â đ ê ô ơ ư` are separate letters of the alphabet, so
  `_ai` ignores only the tone marks: `nguyên` = `Nguyễn`, but `nguyen` ≠ `Nguyễn` and `dao` ≠ `Đào`.
* For search typed **without any Vietnamese marks**, use `utf8mb4_uca1400_ai_ci` (root collation:
  `pho` = `phở`, `dao` = `Đào`) on a search column, or store a folded copy. The price: `Đ` sorts
  like `D`.
* Think about which columns must stay exact (codes, e-mails — `_bin` if needed).

Reference solution: [solution/solution.sql](solution/solution.sql).
