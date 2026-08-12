SELECT
    department_id,
    department_name,
    manager_id,
    location_id
FROM {{ source('hr_raw', 'departments') }}
