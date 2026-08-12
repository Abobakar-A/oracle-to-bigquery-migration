SELECT
    country_id,
    country_name,
    region_id
FROM {{ source('hr_raw', 'countries') }}
