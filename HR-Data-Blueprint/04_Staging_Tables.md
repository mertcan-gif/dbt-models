# Staging Tables

## Location: `models/stages/`

Staging tables clean, normalize, and map raw source data for further transformation.

### Example Staging Tables
- `stg__hr_kpi_t_dim_employeelist`: Combines multiple sources, filters active employees, maps collar type, joins business area/company info.
- `stg__hr_kpi_v_sf_activepersonnel`: Cleans and standardizes SuccessFactors active personnel data.
- `stg_hr_kpi_v_sf_personnellist`: Personnel list with detailed employee attributes.

*(See SQL files in stages/hr_kpi/ and stages/sf_odata/ for details)*
