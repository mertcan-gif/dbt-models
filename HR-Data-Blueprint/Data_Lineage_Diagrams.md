# Data Lineage Diagrams

Visual diagrams of data flow from sources to marts for key HR models. Use Mermaid syntax in Obsidian for interactive diagrams.

## Example: HR Employee Lineage
```mermaid
graph TD
    raw__hr_kpi_t_sf_activepersonnel --> stg_hr_kpi_v_sf_personnellist
    stg_hr_kpi_v_sf_personnellist --> stg__hr_kpi_t_dim_employeelist
    stg__hr_kpi_t_dim_employeelist --> dm__hr_kpi_t_dim_employees
    dm__hr_kpi_t_dim_employees --> dm__hr_kpi_t_dim_activepersonnel
```

## Example: Leave Data Lineage
```mermaid
graph TD
    raw__hr_kpi_t_sf_employee_time --> dm__hr_kpi_t_dim_personnelleave
    raw__hr_kpi_t_sf_timeaccount --> dm__hr_kpi_t_dim_personnelleave
    raw__hr_kpi_t_sf_timeaccountdetails --> dm__hr_kpi_t_dim_personnelleave
```

*(Expand with more diagrams for other KPIs and domains)*
