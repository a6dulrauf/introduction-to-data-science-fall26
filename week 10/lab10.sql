-- Week 10 lab: joins on shop.db
-- L1: delivered orders and revenue per city
SELECT cu.city, COUNT(*) AS orders, ROUND(SUM(o.total_amount)) AS revenue
FROM orders AS o
INNER JOIN customers AS cu ON cu.customer_id = o.customer_id
WHERE o.status = 'delivered'
GROUP BY cu.city
ORDER BY revenue DESC;

-- L2: top 5 products by delivered revenue (three tables)
SELECT p.name, p.category,
       SUM(oi.quantity) AS units,
       ROUND(SUM(oi.quantity * oi.unit_price * (1 - COALESCE(oi.discount, 0)))) AS revenue
FROM order_items AS oi
INNER JOIN orders   AS o ON o.order_id   = oi.order_id
INNER JOIN products AS p ON p.product_id = oi.product_id
WHERE o.status = 'delivered'
GROUP BY p.product_id, p.name, p.category
ORDER BY revenue DESC
LIMIT 5;

-- L3: customers who never had a delivered order (anti-join)
SELECT cu.customer_id, cu.name, cu.city
FROM customers AS cu
LEFT JOIN orders AS o
       ON o.customer_id = cu.customer_id AND o.status = 'delivered'
WHERE o.order_id IS NULL;

-- L4: fan-out. WRONG first, then RIGHT
SELECT COUNT(*) AS rows_after_join, SUM(o.total_amount) AS wrong_total
FROM orders AS o
INNER JOIN order_items AS oi ON oi.order_id = o.order_id
WHERE o.status = 'delivered';

SELECT COUNT(*) AS orders, SUM(total_amount) AS right_total
FROM orders
WHERE status = 'delivered';
