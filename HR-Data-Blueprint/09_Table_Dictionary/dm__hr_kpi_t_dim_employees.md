# dm__hr_kpi_t_dim_employees

**Location:** models/marts/hr_kpi/dm__hr_kpi_t_dim_employees.sql

## Description
Master dimension table for employees. Combines HR attributes, organizational info, and business area mapping. Used for reporting and analytics.

## Key Columns
- `user_id`: Unique employee identifier
- `employee_status`: Employment status (active, terminated)
- `name`, `surname`, `full_name`, `gender`, `date_of_birth`
- `manager_user_id`, `manager_name_surname`
- `payroll_company`, `payroll_company_code`
- `business_area`, `rls_region`, `rls_group`, `rls_company`, `rls_businessarea`
- `position`, `position_group`, `workplace`, `job_start_date`, `job_end_date`, `seniority_base_date`
- `global_id`, `sap_id`, `email_address`
- `total_team_size`, `team_member_size`

## Source Tables
- Staged from `stg__hr_kpi_t_dim_employeelist` and other HR sources

## Data Quality Checks
- `unique` and `not_null` tests on `user_id`
- Employment status mapped and validated

## Transformations
- Maps Turkish employment status to business terms
- Joins organizational and business area info
- Calculates full name and gender
