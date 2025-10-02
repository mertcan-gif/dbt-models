# dm__hr_kpi_t_dim_activepersonnel

**Location:** models/marts/hr_kpi/dm__hr_kpi_t_dim_activepersonnel.sql

## Description
Dimension table for active personnel, combining HR attributes and organizational mapping. Used for reporting on currently active employees.

## Key Columns
- `rls_region`, `rls_group`, `rls_company`, `rls_businessarea`: Organizational mapping
- All columns from `stg_hr_kpi_v_sf_personnellist` (see its documentation)

## Source Tables
- `dm__hr_kpi_t_dim_hrall`: Used for matching and filtering by region, group, company, business area
- `stg_hr_kpi_v_sf_personnellist`: Main personnel data

## Data Quality Checks
- Ensures only latest record per `sf_id_number` using `ROW_NUMBER()`
- Filters for English language records
- Joins only matched personnel

## Transformations
- Combines personnel data with organizational mapping
- Filters and deduplicates records
