-- Smart Logistics & Delivery Analytics System
-- SQL Analysis

-- 1. Total Records
SELECT COUNT(*) AS total_records
FROM integrated_sales_data;


-- 2. Total Sales
SELECT ROUND(SUM(price)::numeric, 2) AS total_sales
FROM integrated_sales_data;


-- 3. Total Orders
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM integrated_sales_data;


-- 4. Average Order Value
SELECT ROUND(
    SUM(price)::numeric / COUNT(DISTINCT order_id), 2
) AS average_order_value
FROM integrated_sales_data;
-- 5. Sales by State
SELECT
    customer_state,
    ROUND(SUM(price)::numeric, 2) AS total_sales
FROM integrated_sales_data
GROUP BY customer_state
ORDER BY total_sales DESC;


-- 6. Top 10 Products
SELECT
    product_id,
    ROUND(SUM(price)::numeric, 2) AS total_sales
FROM integrated_sales_data
WHERE product_id IS NOT NULL
GROUP BY product_id
ORDER BY total_sales DESC
LIMIT 10;


-- 7. Monthly Sales
SELECT
    DATE_TRUNC('month', order_purchase_timestamp::timestamp) AS sales_month,
    ROUND(SUM(price)::numeric, 2) AS monthly_sales
FROM integrated_sales_data
GROUP BY sales_month
ORDER BY sales_month;


-- 8. Average Delivery Time
SELECT
    ROUND(AVG(EXTRACT(EPOCH FROM (
        order_delivered_customer_date::timestamp
        - order_purchase_timestamp::timestamp
    )) / 86400)::numeric, 2) AS avg_delivery_days
FROM integrated_sales_data
WHERE order_delivered_customer_date IS NOT NULL
AND order_purchase_timestamp IS NOT NULL;


-- 9. Payment Methods
SELECT
    payment_type,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(payment_value)::numeric, 2) AS total_payment
FROM payments
WHERE payment_type IS NOT NULL
GROUP BY payment_type
ORDER BY total_orders DESC;


-- 10. Customer Reviews
SELECT
    ROUND(AVG(review_score)::numeric, 2) AS average_review_score,
    COUNT(DISTINCT order_id) AS reviewed_orders
FROM integrated_sales_data
WHERE review_score IS NOT NULL;


-- 11. Orders by Status
SELECT
    order_status,
    COUNT(DISTINCT order_id) AS total_orders
FROM integrated_sales_data
GROUP BY order_status
ORDER BY total_orders DESC;


-- 12. Delayed Orders
SELECT
    COUNT(DISTINCT order_id) AS delayed_orders
FROM integrated_sales_data
WHERE order_delivered_customer_date IS NOT NULL
AND order_estimated_delivery_date IS NOT NULL
AND order_delivered_customer_date::timestamp
    > order_estimated_delivery_date::timestamp;


-- 13. Delay Rate
SELECT
    ROUND(
        100.0 * COUNT(DISTINCT CASE
            WHEN order_delivered_customer_date::timestamp
                 > order_estimated_delivery_date::timestamp
            THEN order_id
        END)
        / COUNT(DISTINCT order_id),
        2
    ) AS delay_rate_percentage
FROM integrated_sales_data
WHERE order_delivered_customer_date IS NOT NULL
AND order_estimated_delivery_date IS NOT NULL;