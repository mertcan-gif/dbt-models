{{
  config(
    materialized = 'table',tags = ['rmg_kpi']
    )
}}

SELECT
rls_region,
rls_group,
rls_company,
rls_businessarea = CONCAT(t001k.bwkey, '_', rls_region),
t001k.bukrs AS company,
t001k.bwkey AS business_area,
f.KALNR_MAT AS cost_account,
CAST(bdatj AS int) AS year_int,
CAST(f.POPER AS int) AS month_int,
c.matnr,
makt.maktx AS material,
CASE 
    WHEN RIGHT(TRIM(lbkum), 1) = '-' THEN (-1) * CAST(LEFT(TRIM(lbkum), LEN(lbkum) - 1) AS FLOAT)
    ELSE CAST(lbkum AS FLOAT)
END AS stock_qty,
meins AS unit,
categ AS category,
CASE 
    WHEN RIGHT(TRIM(SALK3), 1) = '-' THEN (-1) * CAST(LEFT(TRIM(SALK3), LEN(SALK3) - 1) AS FLOAT)
    ELSE CAST(SALK3 AS FLOAT)
END AS amount,
waers AS currency
FROM {{ source('stg_s4_odata', 'raw__s4hana_t_sap_fcml_rep_v_kalnrfiltered') }} f
LEFT JOIN {{ source('stg_s4_odata', 'raw__s4hana_t_sap_ckmlhd') }} c ON f.KALNR_MAT = c.kalnr
LEFT JOIN {{ source('stg_s4_odata', 'raw__s4hana_t_sap_t001k') }} t001k ON c.bwkey = t001k.bwkey
LEFT JOIN {{ source('stg_s4_odata', 'raw__s4hana_t_sap_makt') }} makt ON c.matnr = makt.matnr
LEFT JOIN {{ ref('dm__dimensions_t_dim_companies') }} comp ON t001k.bukrs = comp.RobiKisaKod
WHERE 1=1
AND CURTP = '10'
AND SUBSTRING(c.matnr, 11, LEN(c.matnr) - 1) LIKE N'7%'
AND makt.spras = 'T'