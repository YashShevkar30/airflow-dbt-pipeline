WITH source AS (
    SELECT * FROM raw.users
)
SELECT
    id AS user_id,
    name,
    email,
    created_at AS user_created_at
FROM source
