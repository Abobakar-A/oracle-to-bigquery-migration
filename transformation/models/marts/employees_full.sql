SELECT
    e.employee_id,
    e.first_name,
    e.last_name,
    e.email,
    e.hire_date,
    e.salary,
    j.job_title,
    d.department_name,
    l.city,
    l.state_province,
    c.country_name
FROM {{ ref('stg_employees') }} e
LEFT JOIN {{ ref('stg_jobs') }} j ON e.job_id = j.job_id
LEFT JOIN {{ ref('stg_departments') }} d ON e.department_id = d.department_id
LEFT JOIN {{ ref('stg_locations') }} l ON d.location_id = l.location_id
LEFT JOIN {{ ref('stg_countries') }} c ON l.country_id = c.country_id
