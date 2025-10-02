{{
  config(
    materialized = 'table',tags = ['rmg_kpi']
    )
}}

SELECT
	rls_region,
	rls_group,
	rls_company,
	rls_businessarea = CONCAT(pwwrk, '_', rls_region),
	t001k.bukrs AS company,
	pwwrk AS business_area,
	plnum AS order_number,
	substring(plaf.matnr, 11, LEN(plaf.matnr) - 1) AS material_code,
	makt.maktx AS material,
	CAST(gsmng AS float) AS order_quantity,
	meins AS unit,
	CAST(psttr AS date) AS [start_date],
	CAST(pedtr AS date) AS end_date,
	verid AS [version] 
FROM {{ source('stg_s4_odata', 'raw__s4hana_t_sap_plaf') }} plaf
LEFT JOIN (select matnr, maktx from  {{ source('stg_s4_odata', 'raw__s4hana_t_sap_makt') }} where spras = 'T') makt ON plaf.matnr = makt.matnr
LEFT JOIN {{ source('stg_s4_odata', 'raw__s4hana_t_sap_t001k') }} t001k ON plaf.pwwrk = t001k.bwkey
LEFT JOIN {{ ref('dm__dimensions_t_dim_companies') }} comp on t001k.bukrs = comp.RobiKisaKod