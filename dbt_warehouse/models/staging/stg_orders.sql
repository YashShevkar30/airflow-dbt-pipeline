WITH source AS (
    SELECT * FROM raw.orders
)
SELECT
    id AS order_id,
    user_id,
    status AS order_status,
    amount AS order_amount,
    created_at AS order_created_at
FROM source
