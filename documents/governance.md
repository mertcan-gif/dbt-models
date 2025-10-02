HR Data Governance Info 
Introduction & Project Overview 
This documentation covers the dbt-based HR data processing project for the company. It describes the data flow, table purposes, data quality checks, lineage, and transformation logic. 
Purpose 
Centralized HR data processing and reporting, leveraging dbt for transformation, quality checks, and lineage tracking. 
Main Data Domains 
- Employees 
- Personnel movements 
- Payroll 
- Organizational structure 
- Time/attendance 
- HR-related KPIs 
Structure 
- Sources: Raw HR data from SAP, SuccessFactors, SharePoint, etc. 
- Staging: Initial cleaning and mapping of raw data 
- Marts: Aggregated, business-ready tables for reporting 
- Macros: Reusable SQL logic 
- Tests: Data quality checks 
 
Data Lineage & Flow 
Overview 
- **Sources**: Raw HR data from various systems (`models/sources/`) 
- **Staging**: Data cleaning, normalization, mapping (`models/stages/`) 
- **Marts**: Aggregated tables for analytics (`models/marts/`) 
- **Macros**: Reusable logic for schema, tests, transformations (`macros/`) 
- **Tests**: Data quality checks (`models/schema.yml`, `macros/generic_test.yml`) 
Example Lineage 
- `raw__hr_kpi_t_sf_activepersonnel` (source) → `stg__hr_kpi_v_sf_activepersonnel` (staging) → `dm__hr_kpi_t_dim_employees` (mart) 
- `raw__hr_kpi_t_sf_personnel_tickets` → `stg_hr_kpi_v_sf_personnellist` → `dm__hr_kpi_t_dim_employees` 
Data Flow Diagram 
*Will be added* 
 
Data Sources 
Location: `models/sources/` 
Example Source Tables 
- `raw__hr_kpi_t_sf_activepersonnel`: Active personnel from SuccessFactors 
- `raw__hr_kpi_t_sf_personnel_tickets`: Personnel tickets from SuccessFactors 
- `raw__hr_kpi_t_sf_positions`: Norm kadro (positions) from SuccessFactors 

**Columns:** 
- company_code 
- fiscal_year 
- vendor_code 
- vendor_name 
- customer_code 
- customer_name 
- current_code 
- reconciliation_statu 
- last_response_date 
- total_amount_last_response 
 
**Description:** This table is a dimensions table that contains information about the vehicles in SAP.
**Columns:** 
- inventroy_place 
- vehicle_model 
- usage_type 
- supplier_code 
- vehicle_brand 
**Upstream Dependencies:** 
 
dm__fms_kpi_t_fact_expenses 
- company 
- documantation_date 
- license_plate 
**Upstream Dependencies:** 
dm__hr_kpi_t_dim_hrall 
**Description:** This is the table from which all data is sourced, and it is fed by an SAC report from SuccessFactors.
 
DM  CSY KPI V FACT ITEMSTOCKLEVELS 
**Location:** models/marts/csy_kpi/dm__csy_kpi_v_fact_itemstocklevels.sql 
- `item_code`, `item_name`, `quantity` 
- `sarf_yada_stoklu_malzeme`: Item type (consumable or stock) 
- `category`, `category_code` 
Source Tables 
- Item type validation 
- Aggregates item quantities by company, business area, warehouse, item 
- Maps item type and category 
- Joins company and item dimension tables 
 
DM  HR KPI T DIM ACTIVEPERSONNEL 
**Location:** models/marts/hr_kpi/dm__hr_kpi_t_dim_activepersonnel.sql 
Description 
**Location:** models/marts/hr_kpi/dm__hr_kpi_t_dim_employees.sql 
Description 
- `business_area`, `rls_region`, `rls_group`, `rls_company`, `rls_businessarea` 
- `global_id`, `sap_id`, `email_address` 
- `total_team_size`, `team_member_size` 
Source Tables 
- Staged from `stg__hr_kpi_t_dim_employeelist` and other HR sources 
Data Quality Checks 
DM  HR KPI T DIM PERSONNELLEAVE 
**Location:** models/marts/hr_kpi/dm__hr_kpi_t_dim_personnelleave.sql 
Key Columns 
- `used_quantity`: Total leave used 
- `used_quantity_final`: Leave used after job start date 
- `remaining_quantity`: Remaining leave balance 
- `accrual_leave`: Most recent leave accrual 
Source Tables 
- Aggregates leave usage and balances per employee 
- Calculates most recent accrual using window functions 
 
**Location:** models/stages/sf_odata/stg_hr_kpi_v_sf_personnellist.sql 
Description 
Staging view for personnel list, combining data from multiple SuccessFactors sources. Filters out Russian personnel, unifies key employee attributes, and prepares data for mart tables. 
Key Columns 
- `sf_system`: Source system identifier (Rpeople, Coach) 
- `user_id`, `global_id`, `sap_id`, `_key`: Employee identifiers 
- `payroll_company_code`, `payroll_company` 
- `cost_center_code`, `cost_center` 
- `country_code`, `country` 
- `employee_area_code`, `employee_area`, `unit_code`, `unit` 
- `employee_group_code`, `employee_group`, `employee_sub_group_code`, `employee_sub_group`, `employee_sub_group_category`, `employee_sub_group_category_code` 
- `termination_date`, `initial_hire_date`, `seniority_base_date` 
Source Tables 
- `stg_hr_kpi_v_sf_new_activepersonnel` 
- `stg__hr_kpi_v_sf_activepersonnel` 
Data Quality Checks 
- Filters out records with `payroll_company_code = 'veri_aktarimi'` 
- Filters for terminated employees in Coach system 
Transformations 
- Combines multiple personnel sources 
- Unifies key columns and identifiers 
- Prepares for further HR mart transformations 
 
STG  HR KPI T DIM EMPLOYEELIST 
**Location:** models/stages/hr_kpi/rmore/stg__hr_kpi_t_dim_employeelist.sql 
Description 
Staging table for employee list. Combines multiple HR sources, filters for active/terminated employees, maps collar type, and joins business area/company info. 
Key Columns 
- `collar_type`: Employee collar type (WHITE COLLAR, BLUE COLLAR) 
- `employee_status`: Employment status (ACTIVE, TERMINATED) 
- `sf_id_number`, `name`, `lastname`, `full_name`, `gender` 
- `company_code`, `company_name`, `actual_working_country` 
- `employment_type`: Rönesans or Subcontractor 
- `source`: Data source identifier 
- `rls_region`, `rls_group`, `rls_company`, `rls_businessarea` 
Source Tables 
- SAP blue collar data 
- SuccessFactors white collar data 
- Country dimension for mapping 
Data Quality Checks 
- Status and collar type mapping 
- Null handling for key fields 
Transformations 
- Maps collar type and employment status 
- Joins country and company info 
- Combines multiple sources into unified employee list 
 
STG  HR KPI T DIM HRALL 
**Location:** models/stages/hr_kpi/stg__hr_kpi_t_dim_hrall.sql 
Description 
Staging table for comprehensive HR personnel data. Combines white collar and other employee sources, standardizes key attributes, and prepares data for mart tables. 
Key Columns 
- `rls_region`, `rls_group`, `rls_company`, `rls_businessarea`, `dwh_data_group`: Organizational mapping 
- `employee_status`, `sf_id_number`, `employee_id`, `adines_number`, `global_id`, `sap_id`, `username` 
- `name`, `surname`, `full_name`, `gender`, `marital_status`, `nationality`, `event_reason`, `country`, `payroll_company`, `cost_center`, `employee_group`, `role_code`, `role`, `ronesans_job_level`, `supervisor_name`, `date_of_birth`, `age`, `language` 
- `a_level_group`, `b_level_company`, `c_level_region`, `d_level_department`, `e_level_unit`, `custom_region`, `actual_working_country`, `actual_working_city`, `collar_type` 
- `dwh_leave`, `dwh_annual_leave`, `dwh_used_leave`: Leave and absence tracking 
Source Tables 
- Combines white collar (`hr_beyaz_yaka`) and other employee sources 
- Joins with dimension tables for mapping 
Data Quality Checks 
- Standardizes and validates key HR attributes 
- Ensures correct mapping of organizational hierarchy 
Transformations 
- Combines multiple sources into unified personnel data 
- Casts and standardizes data types 
- Prepares for further aggregation in mart tables 
