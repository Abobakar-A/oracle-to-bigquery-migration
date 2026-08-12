SELECT
    location_id,
    street_address,
    postal_code,
    city,
    state_province,
    country_id
FROM {{ source('hr_raw', 'locations') }}
