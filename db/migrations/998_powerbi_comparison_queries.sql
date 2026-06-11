-- Power BI comparison queries after switching PBIX source to PostgreSQL.
-- These are read-only validation queries.

SELECT 'Fact_Revenue' AS object_name, count(*) AS row_count FROM pbi."Fact_Revenue"
UNION ALL SELECT 'Fact_Expense', count(*) FROM pbi."Fact_Expense"
UNION ALL SELECT 'Fact_Headcount', count(*) FROM pbi."Fact_Headcount"
UNION ALL SELECT 'Raw_Data_Revenue', count(*) FROM pbi."Raw_Data_Revenue"
UNION ALL SELECT 'FRBI_Finance', count(*) FROM pbi."FRBI_Finance"
UNION ALL SELECT 'PnLBBU_Finance', count(*) FROM pbi."PnLBBU_Finance"
UNION ALL SELECT 'Data_Plan', count(*) FROM pbi."Data_Plan"
UNION ALL SELECT 'Data_Y25', count(*) FROM pbi."Data_Y25"
UNION ALL SELECT 'Data_Plan_2026_Summary', count(*) FROM pbi."Data_Plan_2026_Summary"
UNION ALL SELECT 'Dim_BU', count(*) FROM pbi."Dim_BU"
UNION ALL SELECT 'Dim_Center', count(*) FROM pbi."Dim_Center"
UNION ALL SELECT 'Dim_FRBI_Mapping', count(*) FROM pbi."Dim_FRBI_Mapping"
UNION ALL SELECT 'Dim_PnLBBU_Mapping', count(*) FROM pbi."Dim_PnLBBU_Mapping"
UNION ALL SELECT 'AccessCode', count(*) FROM pbi."AccessCode"
UNION ALL SELECT 'AccessMap', count(*) FROM pbi."AccessMap"
UNION ALL SELECT 'Dim_Date', count(*) FROM pbi."Dim_Date"
UNION ALL SELECT 'PnLBBUD Columns', count(*) FROM pbi."PnLBBUD Columns"
UNION ALL SELECT 'Dim_BU_Extended', count(*) FROM pbi."Dim_BU_Extended"
UNION ALL SELECT 'AccessMap_PNL_BU_DETAIL', count(*) FROM pbi."AccessMap_PNL_BU_DETAIL"
ORDER BY object_name;

SELECT
    COALESCE(sum("Revenue"), 0) AS total_revenue
FROM pbi."Fact_Revenue";

SELECT
    COALESCE(sum("Phát sinh Nợ"), 0) AS total_debit,
    COALESCE(sum("Phát sinh Có"), 0) AS total_credit
FROM pbi."Fact_Expense";

SELECT
    COALESCE(sum("MM"), 0) AS total_mm
FROM pbi."Fact_Headcount";

SELECT
    'FRBI_Finance' AS object_name,
    count(*) AS row_count,
    COALESCE(sum("Revenue"), 0) AS total_revenue
FROM pbi."FRBI_Finance";

SELECT
    'PnLBBU_Finance' AS object_name,
    count(*) AS row_count,
    COALESCE(sum("Revenue"), 0) AS total_revenue
FROM pbi."PnLBBU_Finance";

SELECT count(*) AS frbi_null_join_key_count
FROM pbi_stg.frbi_finance
WHERE join_key IS NULL OR btrim(join_key) = '';

SELECT count(*) AS pnlbbu_null_join_key_count
FROM pbi_stg.pnlbbu_finance
WHERE join_key IS NULL OR btrim(join_key) = '';

SELECT DISTINCT f.join_key AS frbi_unmatched_join_key
FROM pbi_stg.frbi_finance f
LEFT JOIN pbi_stg.dim_frbi_mapping m
    ON f.join_key = m.join_key
WHERE f.join_key IS NOT NULL
  AND btrim(f.join_key) <> ''
  AND m.join_key IS NULL
ORDER BY f.join_key;

SELECT DISTINCT f.join_key AS pnlbbu_unmatched_join_key
FROM pbi_stg.pnlbbu_finance f
LEFT JOIN pbi_stg.dim_pnlbbu_mapping m
    ON f.join_key = m.join_key
WHERE f.join_key IS NOT NULL
  AND btrim(f.join_key) <> ''
  AND m.join_key IS NULL
ORDER BY f.join_key;

WITH fact_bu AS (
    SELECT bu FROM pbi_stg.fact_revenue
    UNION SELECT bu FROM pbi_stg.fact_expense
    UNION SELECT bu FROM pbi_stg.fact_headcount
    UNION SELECT bu FROM pbi_stg.frbi_finance
    UNION SELECT bu FROM pbi_stg.pnlbbu_finance
), normalized_fact AS (
    SELECT DISTINCT
        UPPER(BTRIM(REGEXP_REPLACE(REPLACE(COALESCE(bu, ''), CHR(160), ' '), '[[:space:]]+', ' ', 'g'))) AS bu_key
    FROM fact_bu
    WHERE COALESCE(BTRIM(bu), '') <> ''
), normalized_dim AS (
    SELECT DISTINCT
        UPPER(BTRIM(REGEXP_REPLACE(REPLACE(COALESCE(bu_key, bu, ''), CHR(160), ' '), '[[:space:]]+', ' ', 'g'))) AS bu_key
    FROM pbi_stg.dim_bu
)
SELECT f.bu_key AS unmatched_bu
FROM normalized_fact f
LEFT JOIN normalized_dim d
    ON f.bu_key = d.bu_key
WHERE d.bu_key IS NULL
ORDER BY f.bu_key;
