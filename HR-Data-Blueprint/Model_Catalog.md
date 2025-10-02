# Model Catalog

A summary of all dbt models in the project, organized by domain/KPI. Each entry links to its table dictionary file.

| Model Name | Path | Type | Description | Tags |
|------------|------|------|-------------|------|
| dm__hr_kpi_t_dim_employees | marts/hr_kpi/dm__hr_kpi_t_dim_employees.sql | Dimension | Master employee dimension table | hr_kpi, employees |
| stg__hr_kpi_t_dim_employeelist | stages/hr_kpi/rmore/stg__hr_kpi_t_dim_employeelist.sql | Staging | Unified employee list from multiple sources | hr_kpi |
| dm__csy_kpi_v_fact_itemstocklevels | marts/csy_kpi/dm__csy_kpi_v_fact_itemstocklevels.sql | Fact | Item stock levels for HR inventory | csy_kpi |
| stg_hr_kpi_v_sf_personnellist | stages/sf_odata/stg_hr_kpi_v_sf_personnellist.sql | Staging | Personnel list from SuccessFactors | sf_odata |
| dm__hr_kpi_t_dim_activepersonnel | marts/hr_kpi/dm__hr_kpi_t_dim_activepersonnel.sql | Dimension | Active personnel dimension | hr_kpi |
| dm__hr_kpi_t_dim_hrall | marts/hr_kpi/dm__hr_kpi_t_dim_hrall.sql | Dimension | Comprehensive HR personnel data | hr_kpi |
| stg__hr_kpi_t_dim_hrall | stages/hr_kpi/stg__hr_kpi_t_dim_hrall.sql | Staging | Staging for HR personnel data | hr_kpi |
| dm__hr_kpi_t_dim_personnelleave | marts/hr_kpi/dm__hr_kpi_t_dim_personnelleave.sql | Dimension | Personnel leave aggregation | hr_kpi, leave |

*(Expand this table as needed for all models)*
