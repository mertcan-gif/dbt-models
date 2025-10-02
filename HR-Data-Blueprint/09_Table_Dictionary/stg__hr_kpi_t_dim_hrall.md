# stg__hr_kpi_t_dim_hrall

**Location:** models/stages/hr_kpi/stg__hr_kpi_t_dim_hrall.sql

## Description
Staging table for comprehensive HR personnel data. Combines white collar and other employee sources, standardizes key attributes, and prepares data for mart tables.

## Key Columns
- `rls_region`, `rls_group`, `rls_company`, `rls_businessarea`, `dwh_data_group`: Organizational mapping
- `employee_status`, `sf_id_number`, `employee_id`, `adines_number`, `global_id`, `sap_id`, `username`
- `name`, `surname`, `full_name`, `gender`, `marital_status`, `nationality`, `event_reason`, `country`, `payroll_company`, `cost_center`, `employee_group`, `role_code`, `role`, `ronesans_job_level`, `supervisor_name`, `date_of_birth`, `age`, `language`
- `a_level_group`, `b_level_company`, `c_level_region`, `d_level_department`, `e_level_unit`, `custom_region`, `actual_working_country`, `actual_working_city`, `collar_type`
- `dwh_leave`, `dwh_annual_leave`, `dwh_used_leave`: Leave and absence tracking

## Source Tables
- Combines white collar (`hr_beyaz_yaka`) and other employee sources
- Joins with dimension tables for mapping

## Data Quality Checks
- Standardizes and validates key HR attributes
- Ensures correct mapping of organizational hierarchy

## Transformations
- Combines multiple sources into unified personnel data
- Casts and standardizes data types
- Prepares for further aggregation in mart tables
