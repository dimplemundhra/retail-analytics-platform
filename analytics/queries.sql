
SELECT COUNT(*) FROM customers;

-- Top revenue products

SELECT product_id,
SUM(total_amount) AS revenue
FROM transactions
GROUP BY product_id
ORDER BY revenue DESC
LIMIT 10;

-- Monthly Sales Trend

SELECT
DATE_TRUNC('month', invoice_date) AS month,
SUM(total_amount) AS revenue
FROM transactions
GROUP BY month
ORDER BY month;

-- Customer Lifetime Value

SELECT
customer_id,
SUM(total_amount) AS lifetime_value
FROM transactions
GROUP BY customer_id
ORDER BY lifetime_value DESC;


-- Product Sales Distribution

SELECT
product_id,
SUM(total_amount) AS revenue
FROM transactions
GROUP BY product_id
ORDER BY revenue DESC
LIMIT 6;


-- Revenue by Customers

SELECT
customer_id,
SUM(total_amount) AS revenue
FROM transactions
GROUP BY customer_id
ORDER BY revenue DESC
LIMIT 10;

-- Monthly Order Count

SELECT DATE_TRUNC('month', invoice_date) AS month,
COUNT(*) AS orders
FROM transactions
GROUP BY month
ORDER BY month