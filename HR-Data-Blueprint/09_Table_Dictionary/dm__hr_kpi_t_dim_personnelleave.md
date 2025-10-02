# dm__hr_kpi_t_dim_personnelleave

**Location:** models/marts/hr_kpi/dm__hr_kpi_t_dim_personnelleave.sql

## Description
Dimension table for personnel leave, aggregating leave usage, remaining leave, and accruals for each employee. Used for HR reporting and compliance.

## Key Columns
- `user_id`: Employee identifier
- `used_quantity`: Total leave used
- `used_quantity_final`: Leave used after job start date
- `remaining_quantity`: Remaining leave balance
- `accrual_leave`: Most recent leave accrual

## Source Tables
- `raw__hr_kpi_t_sf_employee_time`: Leave usage
- `raw__hr_kpi_t_sf_employees`: Employee details
- `raw__hr_kpi_t_sf_timeaccount`: Leave account
- `raw__hr_kpi_t_sf_timeaccountdetails`: Leave account details

## Data Quality Checks
- Filters for valid leave records (dates, account status)
- Ensures correct aggregation and joins

## Transformations
- Aggregates leave usage and balances per employee
- Calculates most recent accrual using window functions
- Joins leave data with employee details
