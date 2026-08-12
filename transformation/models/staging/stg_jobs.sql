SELECT
    job_id,
    job_title,
    min_salary,
    max_salary
FROM {{ source('hr_raw', 'jobs') }}
