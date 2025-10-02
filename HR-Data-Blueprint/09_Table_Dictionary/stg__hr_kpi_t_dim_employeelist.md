# stg__hr_kpi_t_dim_employeelist

**Location:** models/stages/hr_kpi/rmore/stg__hr_kpi_t_dim_employeelist.sql

## Description
Staging table for employee list. Combines multiple HR sources, filters for active/terminated employees, maps collar type, and joins business area/company info.

## Key Columns
- `collar_type`: Employee collar type (WHITE COLLAR, BLUE COLLAR)
- `employee_status`: Employment status (ACTIVE, TERMINATED)
- `sf_id_number`, `name`, `lastname`, `full_name`, `gender`
- `company_code`, `company_name`, `actual_working_country`
- `employment_type`: Rönesans or Subcontractor
- `source`: Data source identifier
- `rls_region`, `rls_group`, `rls_company`, `rls_businessarea`

## Source Tables
- SAP blue collar data
- SuccessFactors white collar data
- Country dimension for mapping

## Data Quality Checks
- Status and collar type mapping
- Null handling for key fields

## Transformations
- Maps collar type and employment status
- Joins country and company info
- Combines multiple sources into unified employee list
