# Column Metadata

Column-level metadata for key tables, including data types, allowed values, and business rules.

## dm__hr_kpi_t_dim_employees
| Column | Data Type | Allowed Values | Business Rules |
|--------|-----------|---------------|---------------|
| user_id | string | unique | Must be present and unique |
| employee_status | string | ACTIVE, TERMINATED | Mapped from Turkish status |
| gender | string | ERKEK, KADIN | Mapped from M/F |
| date_of_birth | date | valid date | Must be present |
| manager_user_id | string | any | Must reference valid user_id |

## dm__csy_kpi_v_fact_itemstocklevels
| Column | Data Type | Allowed Values | Business Rules |
|--------|-----------|---------------|---------------|
| item_code | string | any | Must be present |
| quantity | float | >= 0 | Cannot be negative |
| sarf_yada_stoklu_malzeme | string | SARF, STOKLU | Derived from item code |

*(Expand for all tables and columns as needed)*
