# Project Overview

This documentation covers the dbt-based HR data processing project for the company. It describes the data flow, table purposes, data quality checks, lineage, and transformation logic.

## Purpose
Centralized HR data processing and reporting, leveraging dbt for transformation, quality checks, and lineage tracking.

## Main Data Domains
- Employees
- Personnel movements
- Payroll
- Organizational structure
- Time/attendance
- HR-related KPIs

## Structure
- Sources: Raw HR data from SAP, SuccessFactors, SharePoint, etc.
- Staging: Initial cleaning and mapping of raw data
- Marts: Aggregated, business-ready tables for reporting
- Macros: Reusable SQL logic
- Tests: Data quality checks
