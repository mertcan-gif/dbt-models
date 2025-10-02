# dm__hr_kpi_t_dim_hrall

**Location:** models/marts/hr_kpi/dm__hr_kpi_t_dim_hrall.sql

## Description
Comprehensive HR dimension table aggregating all personnel data, including organizational, demographic, and employment attributes. Serves as a base for other HR mart tables.

## Key Columns
- `rls_region`, `rls_group`, `rls_company`, `rls_businessarea`, `dwh_data_group`: Organizational mapping
- `employee_status`, `sf_id_number`, `employee_id`, `adines_number`, `global_id`, `sap_id`, `username`
- `name`, `surname`, `full_name`, `gender`, `marital_status`, `nationality`, `event_reason`, `country`, `payroll_company`, `cost_center`, `employee_group`, `role_code`, `role`, `ronesans_job_level`, `supervisor_name`, `date_of_birth`, `age`, `language`
- `a_level_group`, `b_level_company`, `c_level_region`, `d_level_department`, `e_level_unit`, `custom_region`, `actual_working_country`, `actual_working_city`, `collar_type`
- `dwh_leave`, `dwh_annual_leave`, `dwh_used_leave`: Leave and absence tracking

## Source Tables
- Aggregates from multiple HR sources and staging tables

## Data Quality Checks
- Ensures mapping of organizational and demographic attributes
- Validates leave and employment status fields

## Transformations
- Combines and standardizes personnel data from various sources
- Maps organizational hierarchy and employment details
