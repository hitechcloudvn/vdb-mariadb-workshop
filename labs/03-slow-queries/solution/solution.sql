-- Reference solution for lab 3: equality columns first, then the sort/range column.
ALTER TABLE perf.orders
  ADD INDEX idx_orders_customer_status_created (customer_id, status, created_at),
  ADD INDEX idx_orders_created (created_at);
ANALYZE TABLE perf.orders;
