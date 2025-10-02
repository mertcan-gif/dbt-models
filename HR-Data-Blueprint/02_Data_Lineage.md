# Data Lineage & Flow

## Overview
- **Sources**: Raw HR data from various systems (`models/sources/`)
- **Staging**: Data cleaning, normalization, mapping (`models/stages/`)
- **Marts**: Aggregated tables for analytics (`models/marts/`)
- **Macros**: Reusable logic for schema, tests, transformations (`macros/`)
- **Tests**: Data quality checks (`models/schema.yml`, `macros/generic_test.yml`)

## Example Lineage
- `raw__hr_kpi_t_sf_activepersonnel` (source) → `stg__hr_kpi_v_sf_activepersonnel` (staging) → `dm__hr_kpi_t_dim_employees` (mart)
- `raw__hr_kpi_t_sf_personnel_tickets` → `stg_hr_kpi_v_sf_personnellist` → `dm__hr_kpi_t_dim_employees`

## Data Flow Diagram
*(Add diagram in Obsidian using Mermaid or similar)*
