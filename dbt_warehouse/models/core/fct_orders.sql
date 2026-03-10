{{ config(materialized='table') }}

WITH orders AS (
    SELECT * FROM {{ ref('stg_orders') }}
),
users AS (
    SELECT * FROM {{ ref('dim_users') }}
)
SELECT
    o.order_id,
    o.user_id,
    u.name AS user_name,
    u.email AS user_email,
    o.order_status,
    o.order_amount,
    o.order_created_at
FROM orders o
LEFT JOIN users u ON o.user_id = u.user_id
