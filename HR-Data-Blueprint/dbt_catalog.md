# Data Journey Catalog

## dm__hr_kpi_t_dim_employees
**Description:** A starter dbt model

**Columns:**
- user_id

**Upstream Dependencies:**

---

## dm__eff_kpi_v_fact_paymentperformance
**Description:** Bu viewda ödenen faturaların bilgileri ve vadesine göre ne zaman ödendiği gibi bilgiler bulunmaktadır.

**Columns:**
- company
- vendor
- vendor_name
- payment_date
- bill_year
- payment_document_no
- general_ledger
- payment_total
- currency
- payment_total_try
- work_area
- work_area_name
- fiscal_year
- invoice_no_in_sap_fi
- invoice_start_date
- remaining_term_day
- remaining_term_date
- document_type_of_invoice
- document_type_name_of_invoice
- sas_no
- remaining_term_day_for_sas_no
- maturity
- interest_rate
- amount_of_interest
- weight_value

**Upstream Dependencies:**

---

## dm__eff_kpi_v_fact_reconciliation
**Description:** Bu viewda yapılan 2023 ve 2024 yılında yapılan mutabakatlar ile ilgili detaylı bilgi bulunmaktadır.

**Columns:**
- company_code
- fiscal_year
- vendor_code
- vendor_name
- customer_code
- customer_name
- current_code
- reconciliation_statu
- statement_start_period
- statement_period_amount
- total_amount
- last_send_email_date
- last_mail_reconciliation_date
- last_mail_total_amount
- last_response_date
- total_amount_last_response
- last_reconciliation_date
- last_reconciliation_total_amount
- reconcilition_ratio
- agreement_reconcilition_ratio

**Upstream Dependencies:**

---

## dm__fms_kpi_t_dim_vehicles
**Description:** Bu tablo SAP'deki araçların bilgilerinin bulunduğu bir dimensions tablosudur.

**Columns:**
- license_plate
- vehicle_owner_company
- vehicle_using_company
- driver_name
- vehicle_responsible_personnel
- inventroy_place
- vehicle_model
- model_year
- supply_type
- usage_type
- supplier_code
- supplier_code
- vehicle_brand
- fuel_type
- vehicle_contract_starting_date
- vehicle_contract_ending_date
- reporting_date

**Upstream Dependencies:**
- dm__hr_kpi_t_dim_hrall

---

## dm__fms_kpi_t_fact_expenses
**Description:** Bu tabloda araçların bakım, trafik cezası, amortisman, yakıt, kasko, kiralama, trafik sigortası ve diğer masraflarının bilgisi bulunmaktadır.

**Columns:**
- supply_type
- company
- business_area
- documantation_date
- license_plate
- currency
- cost_wsl
- cost_hsl

**Upstream Dependencies:**

---

## dm__hr_kpi_t_dim_hrall
**Description:** Bu tablo tüm verilerin alındığı tablodur ve Successfactorden alınan SAC rapordan beslenir

**Columns:**
- global_id
- d_level_department

**Upstream Dependencies:**

---

