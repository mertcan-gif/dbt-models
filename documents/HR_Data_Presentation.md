# HR Data Blueprint Presentation

---

## Introduction & Project Overview
Centralized HR data processing and reporting, leveraging dbt for transformation, quality checks, and lineage tracking.

---

## Data Lineage & Flow
- **Sources**: Raw HR data from various systems (`models/sources/`)
- **Staging**: Data cleaning, normalization, mapping (`models/stages/`)
- **Marts**: Aggregated tables for analytics (`models/marts/`)
- **Macros**: Reusable logic for schema, tests, transformations (`macros/`)
- **Tests**: Data quality checks (`models/schema.yml`, `macros/generic_test.yml`)

Example Lineage:
- `raw__hr_kpi_t_sf_activepersonnel` (source) → `stg__hr_kpi_v_sf_activepersonnel` (staging) → `dm__hr_kpi_t_dim_employees` (mart)
- `raw__hr_kpi_t_sf_personnel_tickets` → `stg_hr_kpi_v_sf_personnellist` → `dm__hr_kpi_t_dim_employees`

---

## Data Sources
- `raw__hr_kpi_t_sf_activepersonnel`: Active personnel from SuccessFactors
- `raw__hr_kpi_t_sf_personnel_tickets`: Personnel tickets from SuccessFactors
- `raw__hr_kpi_t_sf_positions`: Norm kadro (positions) from SuccessFactors
- `raw__hr_kpi_t_sf_employee_time`: Leave information

---

## Staging Tables
- `stg__hr_kpi_t_dim_employeelist`: Combines multiple sources, filters active employees, maps collar type, joins business area/company info.
- `stg__hr_kpi_v_sf_activepersonnel`: Cleans and standardizes SuccessFactors active personnel data.
- `stg_hr_kpi_v_sf_personnellist`: Personnel list with detailed employee attributes.

---

## Mart Tables
- `dm__hr_kpi_t_dim_employees`: Master employee dimension table
- `dm__csy_kpi_v_fact_itemstocklevels`: Item stock levels fact table
- `dm__to_kpi_t_dim_projects`: Project dimension with personnel counts

---

## Macros & Reusable Logic
- `generate_schema_name.sql`: Customizes schema naming
- `generic_test.yml`: Defines generic tests (unique, date order)
- `nullify_string_nulls.sql`: Handles null string values
- `range_check.sql`: Range validation

---

## Data Quality Checks
- `unique_test`: Ensures column values are unique
- `date_order_test`: Validates start dates precede end dates
- `unique`, `not_null` on primary keys and important fields
- Custom macros for schema naming, null handling, and other logic

---

## Transformations
Transformations clean, standardize, and aggregate data for business use.
- Mapping collar type (`White Collar`, `Blue Collar`)
- Calculating personnel by group/type
- Handling missing/invalid IDs and dates
- Aggregating man-hours and personnel counts

---

# Data Journey Catalog & Table Dictionary

## dm__hr_kpi_t_dim_employees
**Location:** models/marts/hr_kpi/dm__hr_kpi_t_dim_employees.sql

### Governance and Ownership
- **Model Owner:** [To be filled]
- **Primary Stakeholders/Consumers:** [To be filled]

### Operational Details (SLAs)
- **Data Freshness:** [To be filled]
- **Service Level Agreement (SLA):** [To be filled]

### Lineage Information
- **Upstream Dependencies:**
  - stg__hr_kpi_t_dim_employees_union_raw
  - stg__hr_kpi_t_dim_levela_union
  - stg__hr_kpi_t_dim_levelb_union
  - stg__hr_kpi_t_dim_levelc_union
  - stg__hr_kpi_t_dim_leveld_union
  - stg__hr_kpi_t_dim_levele_union
  - stg__hr_kpi_t_dim_sf_rls
- **Downstream Consumers:** [To be filled]

### Column-Level Data Dictionary
| Column Name              | Definition/Description                                 |
|-------------------------|--------------------------------------------------------|
| user_id                 | Unique employee identifier                             |
| employee_status         | Employment status (active, terminated)                 |
| name, surname, full_name| Employee name fields                                   |
| gender                  | Gender (M/F)                                           |
| date_of_birth           | Date of birth                                          |
| manager_user_id         | Manager's user ID                                      |
| manager_name_surname    | Manager's name and surname                             |
| payroll_company         | Payroll company                                        |
| payroll_company_code    | Payroll company code                                   |
| business_area           | Business area                                          |
| rls_region, rls_group, rls_company, rls_businessarea | Organizational mapping    |
| position, position_group| Position details                                       |
| workplace               | Workplace                                              |
| job_start_date, job_end_date, seniority_base_date | Employment dates             |
| global_id, sap_id, email_address | Identifiers                                   |
| total_team_size, team_member_size | Team size metrics                            |
| ...                     | ...                                                    |

---

## dm__eff_kpi_v_fact_paymentperformance
**Location:** models/marts/eff_kpi/dm__eff_kpi_v_fact_paymentperformance.sql

### Governance and Ownership
- **Model Owner:** [To be filled]
- **Primary Stakeholders/Consumers:** [To be filled]

### Operational Details (SLAs)
- **Data Freshness:** [To be filled]
- **Service Level Agreement (SLA):** [To be filled]

### Lineage Information
- **Upstream Dependencies:**
  - source('stg_s4_odata', 'raw__s4hana_t_sap_kalemdetayset')
  - dm__dimensions_t_dim_companies
- **Downstream Consumers:** [To be filled]

### Column-Level Data Dictionary
| Column Name              | Definition/Description                                 |
|-------------------------|--------------------------------------------------------|
| company                 | Company code                                           |
| vendor                  | Vendor code                                            |
| vendor_name             | Vendor name                                            |
| payment_date            | Payment date                                           |
| bill_year               | Bill year                                              |
| payment_document_no     | Payment document number                                |
| general_ledger          | General ledger code                                    |
| payment_total           | Payment total (float)                                  |
| currency                | Currency code                                          |
| payment_total_try       | Payment total in TRY                                   |
| work_area               | Work area code                                         |
| work_area_name          | Work area name                                         |
| fiscal_year             | Fiscal year                                            |
| invoice_no_in_sap_fi    | Invoice number in SAP FI                               |
| invoice_start_date      | Invoice start date                                     |
| remaining_term_day      | Remaining term (days)                                  |
| remaining_term_date     | Remaining term date                                    |
| document_type_of_invoice| Document type of invoice                               |
| document_type_name_of_invoice | Document type name of invoice                    |
| sas_no                  | SAS number                                             |
| remaining_term_day_for_sas_no | Remaining term for SAS number                    |
| maturity                | Maturity (days)                                        |
| interest_rate           | Interest rate                                          |
| amount_of_interest      | Amount of interest                                     |
| weight_value            | Weight value                                           |
| db_upload_timestamp     | DB upload timestamp                                    |
| ...                     | ...                                                    |

---

## dm__fms_kpi_t_fact_expenses
**Location:** models/marts/fms_kpi/dm__fms_kpi_t_fact_expenses.sql

### Governance and Ownership
- **Model Owner:** [To be filled]
- **Primary Stakeholders/Consumers:** [To be filled]

### Operational Details (SLAs)
- **Data Freshness:** [To be filled]
- **Service Level Agreement (SLA):** [To be filled]

### Lineage Information
- **Upstream Dependencies:**
  - stg__fms_kpi_t_fact_expenses
- **Downstream Consumers:** [To be filled]

### Column-Level Data Dictionary
| Column Name              | Definition/Description                                 |
|-------------------------|--------------------------------------------------------|
| supply_type              | Rental/owned vehicle info ('K' = Rental, 'O' = Owned) |
| company                  | Company for the expense                               |
| business_area            | Business area for the expense                         |
| documantation_date       | Document date for the expense                         |
| license_plate            | Vehicle license plate                                 |
| currency                 | Currency of the expense                               |
| cost_wsl                 | Expense amount in document currency                   |
| cost_hsl                 | Expense amount in national currency                   |
| ...                      | ...                                                   |

---

## dm__hr_kpi_t_dim_hrall
**Location:** models/marts/hr_kpi/dm__hr_kpi_t_dim_hrall.sql

### Governance and Ownership
- **Model Owner:** [To be filled]
- **Primary Stakeholders/Consumers:** [To be filled]

### Operational Details (SLAs)
- **Data Freshness:** [To be filled]
- **Service Level Agreement (SLA):** [To be filled]

### Lineage Information
- **Upstream Dependencies:**
  - Multiple HR sources and staging tables
- **Downstream Consumers:** [To be filled]

### Column-Level Data Dictionary
| Column Name              | Definition/Description                                 |
|-------------------------|--------------------------------------------------------|
| global_id                | Primary key, critical identifier                      |
| d_level_department       | Department information                                |
| ...                      | ...                                                   |

---

## dm__csy_kpi_v_fact_itemstocklevels
**Location:** models/marts/csy_kpi/dm__csy_kpi_v_fact_itemstocklevels.sql

### Governance and Ownership
- **Model Owner:** [To be filled]
- **Primary Stakeholders/Consumers:** [To be filled]

### Operational Details (SLAs)
- **Data Freshness:** [To be filled]
- **Service Level Agreement (SLA):** [To be filled]

### Lineage Information
- **Upstream Dependencies:**
  - stg__csy_kpi_v_fact_itemstocklevels
- **Downstream Consumers:** [To be filled]

### Column-Level Data Dictionary
| Column Name              | Definition/Description                                 |
|-------------------------|--------------------------------------------------------|
| company                  | Company name/code                                     |
| business_area            | Business area                                         |
| warehouse_name           | Warehouse name                                        |
| item_code                | Item code                                             |
| item_name                | Item name                                             |
| quantity                 | Quantity                                              |
| rls_region, rls_group, rls_company, rls_businessarea | Organizational mapping    |
| sarf_yada_stoklu_malzeme | Item type (consumable/stock)                          |
| category, category_code  | Item category info                                    |
| ...                      | ...                                                   |

---

## Table Dictionary

(Include all table dictionary content here, formatted as above)

---

