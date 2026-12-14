-- Q1: how many orders per status?
SELECT status, COUNT(*) AS orders
FROM orders
GROUP BY status
ORDER BY orders DESC;

-- Q2: top 5 customers by delivered revenue
SELECT customer_id, COUNT(*) AS orders, ROUND(SUM(total_amount)) AS revenue
FROM orders
WHERE status = 'delivered'
GROUP BY customer_id
ORDER BY revenue DESC
LIMIT 5;

-- Q2b: customers with more than 12 delivered orders
SELECT customer_id, COUNT(*) AS orders
FROM orders
WHERE status = 'delivered'
GROUP BY customer_id
HAVING COUNT(*) > 12
ORDER BY orders DESC;

-- Q3: top 5 products by revenue (product_id for now)
SELECT product_id,
       ROUND(SUM(quantity * unit_price * (1 - COALESCE(discount, 0)))) AS revenue
FROM order_items
GROUP BY product_id
ORDER BY revenue DESC
LIMIT 5;

-- Q4: delivered revenue by month
SELECT strftime('%Y-%m', order_date) AS month,
       COUNT(*) AS orders,
       ROUND(SUM(total_amount)) AS revenue
FROM orders
WHERE status = 'delivered'
GROUP BY month
ORDER BY month;

-- Q5a: payments per method
SELECT method, COUNT(*) AS payments
FROM payments
GROUP BY method
ORDER BY payments DESC;

-- Q5b: unpaid orders (no paid date)
SELECT COUNT(*) AS unpaid
FROM payments
WHERE paid_date IS NULL;

-- Q6: order size with CASE
SELECT CASE WHEN total_amount < 5000 THEN 'small'
            WHEN total_amount < 15000 THEN 'medium'
            ELSE 'large' END AS size,
       COUNT(*) AS orders
FROM orders
GROUP BY size
ORDER BY orders DESC;
