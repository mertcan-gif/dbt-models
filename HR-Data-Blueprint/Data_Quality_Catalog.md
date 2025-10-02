# Data Quality Catalog

A summary of all data quality tests and coverage across dbt models.

| Model Name | Column | Test Type | Description |
|------------|--------|-----------|-------------|
| dm__hr_kpi_t_dim_employees | user_id | unique, not_null | Ensures unique and present employee IDs |
| stg__hr_kpi_t_dim_employeelist | sf_id_number | not_null | Ensures present employee IDs |
| dm__csy_kpi_v_fact_itemstocklevels | item_code | not_null | Ensures present item codes |
| dm__hr_kpi_t_dim_personnelleave | user_id | not_null | Ensures present employee IDs |
| All models | Various | custom macros | Generic tests (date order, range, null handling) |

*(Expand this table for all models and columns with tests)*
