# stg_hr_kpi_v_sf_personnellist

**Location:** models/stages/sf_odata/stg_hr_kpi_v_sf_personnellist.sql

## Description
Staging view for personnel list, combining data from multiple SuccessFactors sources. Filters out Russian personnel, unifies key employee attributes, and prepares data for mart tables.

## Key Columns
- `sf_system`: Source system identifier (Rpeople, Coach)
- `user_id`, `global_id`, `sap_id`, `_key`: Employee identifiers
- `payroll_company_code`, `payroll_company`
- `cost_center_code`, `cost_center`
- `country_code`, `country`
- `employee_area_code`, `employee_area`, `unit_code`, `unit`
- `employee_group_code`, `employee_group`, `employee_sub_group_code`, `employee_sub_group`, `employee_sub_group_category`, `employee_sub_group_category_code`
- `termination_date`, `initial_hire_date`, `seniority_base_date`

## Source Tables
- `stg_hr_kpi_v_sf_new_activepersonnel`
- `stg__hr_kpi_v_sf_activepersonnel`

## Data Quality Checks
- Filters out records with `payroll_company_code = 'veri_aktarimi'`
- Filters for terminated employees in Coach system

## Transformations
- Combines multiple personnel sources
- Unifies key columns and identifiers
- Prepares for further HR mart transformations
