{{
  config(
    materialized = 'table',tags = ['rmg_kpi']
    )
}}

WITH nums AS (
    SELECT TOP (1000) ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) - 1 AS n
	FROM master.dbo.spt_values
	WHERE type = 'P'
),
 
main_cte AS (
	SELECT 
		mast.werks as business_area,
		SUBSTRING(mast.matnr  , 11, LEN(mast.matnr ) - 1) AS material_code,
		idnrk AS raw_material_code,
        makt.maktx AS raw_material,
		stpo.stlnr AS product_tree,
		menge AS stock_qty,
		stpo.meins AS unit,
		datuv,
		valid_to,
		CAST(DATEADD(DAY, n, datuv) AS DATE) AS [date]
	FROM {{ source('stg_s4_odata', 'raw__s4hana_t_sap_mast') }} mast
	LEFT JOIN {{ source('stg_s4_odata', 'raw__s4hana_t_sap_stpo') }} stpo on mast.stlnr = stpo.stlnr
	LEFT JOIN {{ source('stg_s4_odata', 'raw__s4hana_t_sap_mara') }} mara on stpo.idnrk = mara.matnr
	LEFT JOIN {{ source('stg_s4_odata', 'raw__s4hana_t_sap_makt') }} makt on mara.matnr = SUBSTRING(makt.matnr , 11, LEN(makt.matnr) - 1)
	CROSS APPLY nums
	WHERE 1=1 
	AND makt.spras = 'T'
	AND DATEADD(DAY, n, datuv) <= 
			CASE 
				WHEN valid_to IS NULL OR valid_to = '99991231' THEN CAST(GETDATE() AS DATE)
				ELSE valid_to
			END
),
concrete_production AS (
	SELECT
		CAST(matdoc.budat AS DATE) as posting_date,
		matdoc.bukrs AS company,
		matdoc.werks AS business_area,
		matdoc.matnr AS material_code,
		makt.maktx AS concrete_description,
		matdoc.meins AS unit,
		SUM(CAST(stockqty AS float)) AS stock_quantity
	FROM {{ source('stg_s4_odata', 'raw__s4hana_t_sap_matdoc') }} matdoc
	LEFT JOIN {{ source('stg_s4_odata', 'raw__s4hana_t_sap_makt') }} makt ON matdoc.matnr = substring(makt.matnr, 11, len(makt.matnr))
	WHERE 1=1
	AND matdoc.bukrs = 'MYS'
	AND spras = 'T'
	AND matdoc.bwart IN ('131', '132')
	AND matdoc.matnr like N'98%'
	GROUP BY 
	matdoc.budat,
	matdoc.bukrs,
	matdoc.werks,
	matdoc.matnr,
	makt.maktx,
	matdoc.meins
)

SELECT 
	rls_region,
	rls_group,
	rls_company,
	rls_businessarea = CONCAT(cte.business_area, '_', rls_region),
	cte.business_area,
	cte.material_code AS concrete_code,
	cp.concrete_description,
	cte.raw_material_code,
	raw_material AS material_description,
	cte.product_tree,
	cte.stock_qty AS material_quantity,
	cte.unit AS material_quantity_unit,
	cte.[date],
	cp.stock_quantity AS concrete_quantity,
	cp.unit AS concrete_quantity_unit,
	planned_material = cte.stock_qty * cp.stock_quantity
FROM main_cte cte
LEFT JOIN concrete_production cp ON cte.material_code = cp.material_code
								 AND cte.business_area = cp.business_area
								 AND cte.[date] = cp.posting_date
LEFT JOIN {{ source('stg_s4_odata', 'raw__s4hana_t_sap_t001k') }} t001k ON cte.business_area = t001k.bwkey
LEFT JOIN {{ ref('dm__dimensions_t_dim_companies') }} dim_comp ON t001k.bukrs = dim_comp.RobiKisaKod
WHERE (cte.stock_qty * cp.stock_quantity) IS NOT NULL