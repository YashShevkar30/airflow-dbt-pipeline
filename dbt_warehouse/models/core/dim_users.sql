{{ config(materialized='table') }}

WITH users AS (
    SELECT * FROM {{ ref('stg_users') }}
)
SELECT
    user_id,
    name,
    email,
    user_created_at
FROM users
