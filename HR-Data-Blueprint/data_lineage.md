# Data Lineage Overview

## vw__dwh_test_kpi_products
**Description:** Products view'ını yaratır.

**Columns:**
- id

**Upstream Dependencies:**

---

## my_second_dbt_model
**Description:** A starter dbt model

**Columns:**
- id

**Upstream Dependencies:**

---

## dm__hr_kpi_t_dim_employees
**Description:** A starter dbt model

**Columns:**
- user_id

**Upstream Dependencies:**
- stg__hr_kpi_t_dim_leveld_union
- stg__hr_kpi_t_dim_levelc_union
- stg__hr_kpi_t_dim_levelb_union
- stg__hr_kpi_t_dim_employees_union_raw
- stg__hr_kpi_t_dim_levele_union
- stg__hr_kpi_t_dim_levela_union
- stg__hr_kpi_t_dim_sf_rls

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
- dm__dimensions_t_dim_companies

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
- dm__dimensions_t_dim_companies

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

## dm__fms_kpi_t_fact_dailyvehicleusagetimes
**Description:** Bu tablo bir aracın start_date ve end_date kolonları arasındaki sürede ne kadar kullandıldığını saat dakika ve saniye olarak ayrı ayrı kolonlarda göstermektedir.

**Columns:**
- node
- driver
- license_plate
- start_date
- end_date
- total_hours
- total_minutes
- total_second

**Upstream Dependencies:**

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
- stg__fms_kpi_t_fact_expenses

---

## dm__fms_kpi_t_fact_fleetutilization
**Description:** Bu tabloda araçların hangi tarihte kaç saat, kaç km kullanıldıklarının bilgisi bulunmaktadır. Bu bilgiler ile aracın verimliliği hesaplanır. Havuz araçlar için günde 4 saat kullanımı sahış araçlar için ise günde 30 km kullanılmaları %100 verimlidir ön kabulu ile verimlilik hesaplanmıştır.

**Columns:**
- date
- license_plate
- usage_type
- total_hours
- total_minutes
- total_second
- daily_distance
- fleet_utilization

**Upstream Dependencies:**
- dm__fms_kpi_t_dim_vehicles
- dm__fms_kpi_t_fact_hourlyvehicledistances
- dm__fms_kpi_t_fact_dailyvehicleusagetimes

---

## dm__fms_kpi_t_fact_hourlyvehicledistances
**Description:** Bu tablo bir aracın start_date ve end_date kolonları arasındaki sürede kaç km kullanıldığını göstermektedir.

**Columns:**
- node
- license_plate
- driver
- finish_km
- daily_distance
- start_date
- end_date

**Upstream Dependencies:**

---

## dm__fms_kpi_t_fact_vehicleidlingtimes
**Description:** Bu tablo bir aracın start_date ve end_date kolonları arasındaki ne kadar rölantide kaldığının bilgisi bulunmaktadır.

**Columns:**
- node
- driver
- license_plate
- idling_hour
- idling_minute
- idling_second
- start_date
- end_date

**Upstream Dependencies:**

---

## dm__fms_kpi_t_fact_vehiclelocations
**Description:** Bu tabloda aracın ilgili saatte hangi konumda olduğu enlem, boylam, şehir, ilçe olarak bilgisi bulunmaktadır.

**Columns:**
- node
- license_plate
- reporting_date
- last_transaction_date
- latitude
- longitude
- velocity
- city
- district

**Upstream Dependencies:**

---

## dm__fms_kpi_t_fact_vehiclemaxspeed
**Description:** Bu tabloda bir aracın hızı 150 km/h geçtiği zamanki verilerini içerir.

**Columns:**
- node
- license_plate
- driver
- speed
- adress
- last_transaction_date

**Upstream Dependencies:**
- dm__hr_kpi_t_dim_hrall

---

## dm__fms_kpi_t_fact_vehiclerevenue
**Description:** Bu tabloda araçtan elde edilen gelir bilgisi bulunmaktadır.

**Columns:**
- vehicle_owner_company
- vehicle_using_company
- license_plate
- invoice_date
- invoice_amount

**Upstream Dependencies:**
- stg__s4hana_t_sap_acdoca

---

## dm__gyg_kpi_t_fact_allrealizedrevenue
**Description:** Bu tablo FC' den gelen ay ve yıl bazında, gruplar ve şirketlere ait gerçekleşen gelirleri içermektedir. Gelirlerin çeyrek dönemlik gerçekleşmeleri bu tablodan temin edilir.

**Columns:**
- rls_region
- rls_group
- rls_company
- rls_businessarea
- group
- company
- fc_company
- year_month
- revenue_try
- revenue_eur

**Upstream Dependencies:**
- dm__dimensions_t_dim_companies
- stg__gyg_kpi_t_fact_realizedrevenue

---

## dm__gyg_kpi_t_fact_allstaticrealizedrevenue
**Description:** Bütçe ekibinden alınan, yıllık bütçe ve genel yönetim giderlerinin bulunduğu tablodur. Gelir bütçeleri bu tablodan temin edilir.

**Columns:**
- rls_region
- rls_group
- rls_company
- rls_businessarea
- group
- company
- type_of_metric
- metric
- year
- eur_value
- try_value

**Upstream Dependencies:**

---

## dm__gyg_kpi_t_fact_gygbudgetrealization
**Description:** Bu tablo mali merkez ve mali kalemlere ait genel yönetim giderlerinin ay ve yıl bazında bütçelerinin, gerçekleşmelerinin ve bütçe versiyonlarının bulunduğu tablodur.

**Columns:**
- rls_region
- rls_group
- rls_company
- rls_businessarea
- group
- company
- fiscal_year
- financial_center_code
- financial_center_description
- commitment_item_code
- commitment_item_code_description
- month
- year_month
- budget_eur
- budget_usd
- budget_try
- realized_eur
- realized_usd
- realized_try
- budget_versions

**Upstream Dependencies:**
- stg__gyg_kpi_t_dim_currencies
- dm__dimensions_t_dim_companies
- stg__gyg_kpi_t_fact_realizedgyg
- stg__gyg_kpi_t_fact_budgetgyg
- stg__gyg_kpi_t_dim_gygmapping

---

## dm__gyg_kpi_t_fact_permanentstaff
**Description:** Bu tablo mali merkezlerin Norm Kadro ve Gerçekleşmelerinin bulunduğu tablodur.

**Columns:**
- rls_region
- rls_group
- rls_company
- rls_businessarea
- year
- month
- company
- financial_center_code
- norm
- actual

**Upstream Dependencies:**
- source:stg_sharepoint'.raw__gyg_kpi_t_fact_hrpermanentstaff
- dm__dimensions_t_dim_companies
- stg__gyg_kpi_t_fact_hrpermanentstaff

---

## dm__hos_kpi_t_fact_hostpitalmaintenance
**Description:** Bu tablo tüm ekipmanların detayını ve ekipmanların planlanan maliyeti ve gerçekeleşen maliyetinin bulunduğu ana tablodur

**Columns:**
- maintenance_period_code
- planned_date
- operation_type
- planned_cost
- realized_cost
- plant
- plant_name
- technical_unit
- equipment_no
- equipment_description
- subequipment_no
- subequipment_description
- operation_description
- equipment_group
- equipment_group_description
- maintenance_period
- maintenance_period_type
- order_opening_date
- order_closing_date
- equipment_type
- responsible_unit
- currency_planned_cost
- currency_realized_cost
- purchase_cost
- storage_cost
- labour_cost

**Upstream Dependencies:**
- stg__hos_kpi_t_fact_hostpitalmaintenance

---

## dm__hos_kpi_t_fact_hospitalrevenue
**Description:** Bu tablo üretim yerleri için gelir bilgisini vermektedir

**Columns:**
- plant
- revenue
- currency

**Upstream Dependencies:**
- dm__dimensions_t_dim_companies

---

## dm__hr_kpi_t_dim_hrall
**Description:** Bu tablo tüm verilerin alındığı tablodur ve Successfactorden alınan SAC rapordan beslenir

**Columns:**
- global_id
- d_level_department

**Upstream Dependencies:**
- stg_hr_kpi_t_sf_new_hrall
- stg__hr_kpi_t_dim_maviyaka_finalized

---

## dm__nwc_kpi_t_fact_tahakkuk
**Description:** Bu tablo tahakkuk verilerinin tutulduğu tablodur. S4HANA'dan ve sharepointten alınan Adjustment excellerinden beslenmektedir

**Columns:**
- rls_region
- rls_group

**Upstream Dependencies:**

---

## dm__rmh_kpi_t_dim_officeareas
**Description:** Bu tabloda ofislerdeki her katın ve içindeki alanların metrekare bilgileri bulunmaktadır.

**Columns:**
- company
- office
- floor
- area_type
- area_size

**Upstream Dependencies:**

---

## dm__rmh_kpi_t_fact_cafeteriacosts
**Description:** Bu tabloda günlük olarak yemekhane maliyetleri, yemek sipariş adedi, yemekhaneyi kullanan kişi sayısı gibi bilgiler bulunmaktadır.

**Columns:**
- company
- date
- office
- number_of_people_in_office
- order_count
- cafeteria_usage
- unit_cost_try
- unit_cost_usd
- unit_cost_eur

**Upstream Dependencies:**
- dm__dimensions_t_dim_dailys4currencies

---

## dm__rmh_kpi_t_fact_cafeteriasurvey
**Description:** Bu tabloda yemekhane anketinin sonuçları bulunmaktadır.

**Columns:**
- company
- start_time
- completion_time
- email
- name
- office_name
- question_number
- question_response

**Upstream Dependencies:**
- stg__rmh_kpi_t_fact_cafeteriasurvey

---

## dm__rmh_kpi_t_fact_officeandfloordistribution
**Description:** Bu tabloda kişilerin hangi tarihler arasında hangi ofis ve katta olduğunun bilgisi bulunmaktadır.

**Columns:**
- sap_id
- full_name
- company
- current_start_date
- current_end_date
- office
- floor
- service

**Upstream Dependencies:**
- stg__rmh_kpi_t_fact_officeandfloordistribution

---

## dm__rmh_kpi_t_fact_officeexpenses
**Description:** Ofislere yapılan maliyetlerin bulunduğu tablodur.

**Columns:**
- group
- company
- current_code
- current_name
- business_area
- fiscal_year
- current_code
- document_date
- material_code
- material_description
- office_name
- document_no
- document_line_item
- general_ledger_account
- category
- contract_number
- contract_eur_value
- contract_usd_value
- contract_try_value
- eur_value
- usd_value
- try_value

**Upstream Dependencies:**
- stg__rmh_kpi_t_fact_worksiteexpenses
- stg__rmh_kpi_t_fact_officeexpenses

---

## stg__gyg_kpi_t_dim_gygmapping
**Description:** Bu tablo tüm mali merkez ve mali kalemlerin maplendiği ve yıl ay bazlı generate edildiği tablodur

**Columns:**
- year_int
- month_int
- financial_center
- commitment_item_code

**Upstream Dependencies:**
- stg__gyg_kpi_t_fact_realizedgygdetailed
- source:stg_dimensions'.raw__dwh_t_dim_dates

---

## stg__gyg_kpi_t_dim_currencies
**Description:** Bu tablo ay ve yıl bazında, TRY para biriminin USD ve EUR dönüşümlerini içermektedir.

**Columns:**
- year
- month
- eur_to_try
- usd_to_try

**Upstream Dependencies:**

---

## stg__gyg_kpi_t_fact_budgetgyg
**Description:** Bu tablo tüm mali merkez ve mali kalemlerin yıl ve ay bazındaki genel yönetim giderleri bütçelerini içermektedir.

**Columns:**
- fiscal_year
- financial_center_description
- financial_center_code
- commitment_item_code
- commitment_item_definition
- year_month
- Month
- budget
- bugdet_version

**Upstream Dependencies:**

---

## stg__gyg_kpi_t_fact_realizedgyg
**Description:** Bu tablo tüm mali merkez ve mali kalemlerin yıl ve ay bazındaki gerçekleşen genel yönetim giderleri tutarlarını içermektedir.

**Columns:**
- year_int
- month_int
- financial_center_code
- commitment_item_code
- amount_try
- amount_usd
- amount_eur

**Upstream Dependencies:**
- stg__gyg_kpi_t_fact_realizedgygdetailed

---

## stg__gyg_kpi_t_fact_realizedrevenue
**Description:** Bu tablo FC' den gelen, şirketlere ait, ay ve yıl bazında ciroların gerçekleşme tutarlarını içermektedir.

**Columns:**
- fc_company
- year_month
- revenue_try
- revenue_eur

**Upstream Dependencies:**

---

## stg__hos_kpi_t_fact_hostpitalmaintenance
**Description:** Bu tablo tüm ekipmanların detayını ve ekipmanların planlanan maliyeti - gerçekeleşen maliyetinin bulunduğu ana tablodur

**Columns:**
- maintenance_period_code
- planned_date
- operation_type
- planned_cost
- realized_cost
- plant
- plant_name
- technical_unit
- equipment_no
- equipment_description
- subequipment_no
- subequipment_description
- operation_description
- equipment_group
- equipment_group_description
- maintenance_period
- maintenance_period_type
- order_opening_date
- order_closing_date
- equipment_type
- responsible_unit
- currency_planned_cost
- currency_realized_cost
- purchase_cost
- storage_cost
- labour_cost

**Upstream Dependencies:**
- dm__dimensions_t_dim_companies

---

