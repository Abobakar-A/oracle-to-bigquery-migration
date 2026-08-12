SELECT
    region_id,
    region_name
FROM {{ source('hr_raw', 'regions') }}
