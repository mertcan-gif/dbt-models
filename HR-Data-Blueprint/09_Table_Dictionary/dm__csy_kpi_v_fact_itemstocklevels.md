# dm__csy_kpi_v_fact_itemstocklevels

**Location:** models/marts/csy_kpi/dm__csy_kpi_v_fact_itemstocklevels.sql

## Description
Fact table for item stock levels, used for HR-related inventory/resource tracking and reporting.

## Key Columns
- `company`, `business_area`, `warehouse_name`
- `item_code`, `item_name`, `quantity`
- `rls_region`, `rls_group`, `rls_company`, `rls_businessarea`
- `sarf_yada_stoklu_malzeme`: Item type (consumable or stock)
- `category`, `category_code`

## Source Tables
- Staged from `stg__csy_kpi_v_fact_itemstocklevels`
- Joins with company, item, and category sources

## Data Quality Checks
- Grouping and aggregation of quantities
- Item type validation

## Transformations
- Aggregates item quantities by company, business area, warehouse, item
- Maps item type and category
- Joins company and item dimension tables
