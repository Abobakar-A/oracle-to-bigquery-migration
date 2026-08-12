SELECT
    employee_id,
    start_date,
    end_date,
    job_id,
    department_id
FROM {{ source('hr_raw', 'job_history') }}
