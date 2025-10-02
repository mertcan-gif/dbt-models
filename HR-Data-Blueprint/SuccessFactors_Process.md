# SuccessFactors Process & Data Documentation

## Overview
This document describes the end-to-end process, data flow, and transformation logic for SuccessFactors (SF) HR data in the dbt project.

## Source Tables
| Table Name                          | Description                                      | Refresh Frequency | Owner  |
|-------------------------------------|--------------------------------------------------|-------------------|--------|
| raw__hr_kpi_t_sf_activepersonnel    | Active personnel from SF                         | Daily             | HR IT  |
| raw__hr_kpi_t_sf_personnel_tickets  | Personnel tickets from SF                        | Daily             | HR IT  |
| raw__hr_kpi_t_sf_positions          | Norm kadro (positions) from SF                   | Weekly            | HR IT  |
| raw__hr_kpi_t_sf_employee_time      | Leave information from SF                        | Daily             | HR IT  |
| raw__hr_kpi_t_sf_timeaccount        | Leave account balances from SF                   | Daily             | HR IT  |
| raw__hr_kpi_t_sf_timeaccountdetails | Leave account details from SF                    | Daily             | HR IT  |

## Data Flow & Lineage
- **Sources:** Data is extracted from SF via API and loaded into raw tables.
- **Staging:** Raw tables are cleaned, mapped, and unified in staging models (e.g., `stg_hr_kpi_v_sf_personnellist`).
- **Mart:** Staged data is aggregated and transformed into business-ready marts (e.g., `dm__hr_kpi_t_dim_employees`, `dm__hr_kpi_t_dim_personnelleave`).

## Key Transformations
- Mapping of employee status, collar type, and business area.
- Aggregation of leave balances and usage.
- Unification of personnel records from multiple SF sources.
- Filtering and deduplication of records.

## Data Quality
- Unique and not_null tests on key identifiers (user_id, sf_id_number).
- Custom macros for date order, range checks, and null handling.
- Validation of leave records and employment status.

## Business Logic
- Only active personnel are included in main marts.
- Leave balances are calculated using latest accruals and usage.
- Personnel tickets and positions are mapped to organizational structure.

## Example Lineage Diagram
See `Data_Lineage_Diagrams.md` for a visual representation of the SuccessFactors data flow.

## Notes
- All SF data is refreshed daily or weekly as per table.
- Data is used for HR analytics, reporting, and compliance.
