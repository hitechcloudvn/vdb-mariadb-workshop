-- Q1: the latest paid orders of one customer (customer screen)
SELECT id, total_vnd, created_at FROM perf.orders
WHERE customer_id = 42 AND status = 'paid'
ORDER BY created_at DESC LIMIT 10;

-- Q2: orders of one day with the customer's province (daily report)
SELECT o.id, o.total_vnd, c.province FROM perf.orders o
JOIN perf.customers c ON c.id = o.customer_id
WHERE o.created_at >= '2026-01-10' AND o.created_at < '2026-01-11';
