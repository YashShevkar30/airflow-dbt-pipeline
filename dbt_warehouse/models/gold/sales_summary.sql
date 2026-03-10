{{ config(materialized='table') }}

WITH fct_orders AS (
    SELECT * FROM {{ ref('fct_orders') }}
)
SELECT
    DATE_TRUNC('day', order_created_at) AS sales_date,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(order_amount) AS total_revenue,
    COUNT(DISTINCT user_id) AS unique_customers
FROM fct_orders
WHERE order_status = 'completed'
GROUP BY 1
ORDER BY 1 DESC
