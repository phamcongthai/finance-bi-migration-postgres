-- Power BI-compatible views.
-- Staging tables keep snake_case names; these views expose the semantic-model names.
-- Drop/recreate views so corrected UTF-8 aliases can replace any previously
-- created mojibake aliases. This never drops schemas, tables, or table data.

DROP VIEW IF EXISTS pbi."AccessMap_PNL_BU_DETAIL";
DROP VIEW IF EXISTS pbi."Dim_BU_Extended";
DROP VIEW IF EXISTS pbi."PnLBBUD Columns";
DROP VIEW IF EXISTS pbi."Dim_Date";
DROP VIEW IF EXISTS pbi."AccessMap";
DROP VIEW IF EXISTS pbi."AccessCode";
DROP VIEW IF EXISTS pbi."Dim_PnLBBU_Mapping";
DROP VIEW IF EXISTS pbi."Dim_FRBI_Mapping";
DROP VIEW IF EXISTS pbi."Dim_Center";
DROP VIEW IF EXISTS pbi."Dim_BU";
DROP VIEW IF EXISTS pbi."Data_Plan_2026_Summary";
DROP VIEW IF EXISTS pbi."Data_Y25";
DROP VIEW IF EXISTS pbi."Data_Plan";
DROP VIEW IF EXISTS pbi."PnLBBU_Finance";
DROP VIEW IF EXISTS pbi."FRBI_Finance";
DROP VIEW IF EXISTS pbi."Fact_Headcount";
DROP VIEW IF EXISTS pbi."Fact_Expense";
DROP VIEW IF EXISTS pbi."Raw_Data_Revenue";
DROP VIEW IF EXISTS pbi."Fact_Revenue";

CREATE OR REPLACE VIEW pbi."Fact_Revenue" AS
SELECT
    source_name AS "Source.Name",
    bu AS "BU",
    month_no AS "Month",
    month_name AS "Month Name",
    revenue AS "Revenue",
    report_date AS "Report Date",
    report_year AS "Report Year",
    report_month AS "Report Month",
    revenue_block AS "Revenue Block"
FROM pbi_stg.fact_revenue;

CREATE OR REPLACE VIEW pbi."Raw_Data_Revenue" AS
SELECT
    source_name AS "Source.Name",
    bu AS "BU",
    month_no AS "Month",
    month_name AS "Month Name",
    revenue AS "Revenue",
    report_date AS "Report Date",
    report_year AS "Report Year",
    report_month AS "Report Month",
    revenue_block AS "Revenue Block"
FROM pbi_stg.raw_data_revenue;

CREATE OR REPLACE VIEW pbi."Fact_Expense" AS
SELECT
    source_name AS "Source.Name",
    ngay_hach_toan AS "Ngày hạch toán",
    dien_giai AS "Diễn giải",
    phat_sinh_no AS "Phát sinh Nợ",
    phat_sinh_co AS "Phát sinh Có",
    bu AS "BU",
    cost_center AS "Cost center",
    cost_items AS "Cost items",
    report_date AS "Report Date",
    report_year AS "Report Year",
    report_month AS "Report Month"
FROM pbi_stg.fact_expense;

CREATE OR REPLACE VIEW pbi."Fact_Headcount" AS
SELECT
    source_name AS "Source.Name",
    cost_center AS "Cost center",
    bu AS "BU",
    mm AS "MM",
    report_year AS "Report Year",
    report_month AS "Report Month",
    report_date AS "Report Date",
    center_order AS "Center Order"
FROM pbi_stg.fact_headcount;

CREATE OR REPLACE VIEW pbi."FRBI_Finance" AS
SELECT
    bu AS "BU",
    revenue AS "Revenue",
    phat_sinh_no AS "Phát sinh Nợ",
    phat_sinh_co AS "Phát sinh Có",
    mm AS "MM",
    report_date AS "Report Date",
    join_key AS "join_key"
FROM pbi_stg.frbi_finance;

CREATE OR REPLACE VIEW pbi."PnLBBU_Finance" AS
SELECT
    bu AS "BU",
    revenue AS "Revenue",
    phat_sinh_no AS "Phát sinh Nợ",
    phat_sinh_co AS "Phát sinh Có",
    mm AS "MM",
    report_date AS "Report Date",
    join_key AS "join_key"
FROM pbi_stg.pnlbbu_finance;

CREATE OR REPLACE VIEW pbi."Data_Plan" AS
SELECT
    y_2026 AS "Y.2026",
    service AS "Service",
    company AS "Company",
    khoi AS "Khối",
    department AS "Department",
    department_raw AS "Department_Raw",
    khoi_mapped AS "_Khối",
    exp_rev_bo_phan AS "EXP/REV
 bộ phận",
    pnl_bo_phan_bod_review AS "PnL bộ phận
(BOD review)",
    exp_rev_total AS "EXP/REV 
Total",
    exp_m_vnd AS "EXP
 (m.VND)",
    rev_m_vnd AS "REV
 (m.VND)",
    pnl_y2025 AS "PnL 
Y2025",
    diff_vs_2024 AS "Diff
(vs 2024)"
FROM pbi_stg.data_plan;

CREATE OR REPLACE VIEW pbi."Data_Y25" AS
SELECT
    metric AS "Metric",
    y2025 AS "Y2025",
    pnl_actual AS "P&L
Actutal",
    pnl_2024 AS "P&L
2024",
    plan_y_2025 AS "Plan Y.2025",
    pnl_plan_worst AS "P&L
Plan (worst)",
    pct_exp AS "%/Exp",
    pnl_plan_y25_base AS "Pnl Plan Y.25
(Base)",
    month_name AS "Month Name",
    value AS "Value",
    month_no AS "Month",
    year AS "Year",
    date AS "Date"
FROM pbi_stg.data_y25;

CREATE OR REPLACE VIEW pbi."Data_Plan_2026_Summary" AS
SELECT
    date AS "Date",
    year AS "Year",
    month_no AS "Month",
    plan_rev_month AS "Plan REV month",
    plan_rev_ytd AS "Plan REV YTD",
    plan_pnl_month AS "Plan PnL month",
    plan_pnl_ytd AS "Plan PnL YTD"
FROM pbi_stg.data_plan_2026_summary;

CREATE OR REPLACE VIEW pbi."Dim_BU" AS
SELECT
    bu AS "BU",
    center AS "Center",
    bu_order AS "BU Order",
    khoi AS "Khối",
    center_for_pnl_cal AS "Center (for PnL Cal)",
    bu_key AS "BU_Key"
FROM pbi_stg.dim_bu;

CREATE OR REPLACE VIEW pbi."Dim_Center" AS
SELECT
    khoi AS "Khối",
    khoi_order AS "Khối Order"
FROM pbi_stg.dim_center;

CREATE OR REPLACE VIEW pbi."Dim_FRBI_Mapping" AS
SELECT
    level_1 AS "Level 1",
    level_2 AS "Level 2",
    level_3 AS "Level 3",
    level_4 AS "Level 4",
    level1_order AS "Level1_Order",
    level2_order AS "Level2_Order",
    level3_order AS "Level3_Order",
    level4_order AS "Level4_Order",
    join_key AS "join_key"
FROM pbi_stg.dim_frbi_mapping;

CREATE OR REPLACE VIEW pbi."Dim_PnLBBU_Mapping" AS
SELECT
    level_1 AS "Level 1",
    level_2 AS "Level 2",
    level_3 AS "Level 3",
    level_4 AS "Level 4",
    level1_order AS "Level1_Order",
    level2_order AS "Level2_Order",
    level3_order AS "Level3_Order",
    level4_order AS "Level4_Order",
    join_key AS "join_key"
FROM pbi_stg.dim_pnlbbu_mapping;

CREATE OR REPLACE VIEW pbi."AccessCode" AS
SELECT
    access_code AS "AccessCode",
    is_admin AS "IsAdmin",
    is_active AS "IsActive"
FROM pbi_stg.access_code;

CREATE OR REPLACE VIEW pbi."AccessMap" AS
SELECT
    access_code AS "AccessCode",
    bu AS "BU",
    page_scope AS "PageScope",
    is_active AS "IsActive"
FROM pbi_stg.access_map;

CREATE OR REPLACE VIEW pbi."Dim_Date" AS
SELECT
    date_value::date AS "Date",
    EXTRACT(YEAR FROM date_value)::int AS "Year",
    TO_CHAR(date_value, 'YYYY-MM') AS "Year-Month",
    ('Q' || EXTRACT(QUARTER FROM date_value)::int)::text AS "Quarter",
    EXTRACT(MONTH FROM date_value)::int AS "Month",
    CASE EXTRACT(MONTH FROM date_value)::int
        WHEN 1 THEN 'Jan'
        WHEN 2 THEN 'Feb'
        WHEN 3 THEN 'Mar'
        WHEN 4 THEN 'Apr'
        WHEN 5 THEN 'May'
        WHEN 6 THEN 'Jun'
        WHEN 7 THEN 'Jul'
        WHEN 8 THEN 'Aug'
        WHEN 9 THEN 'Sep'
        WHEN 10 THEN 'Oct'
        WHEN 11 THEN 'Nov'
        WHEN 12 THEN 'Dec'
    END AS "Month Name"
FROM generate_series('2026-01-01'::date, '2100-01-01'::date, interval '1 day') AS s(date_value);

CREATE OR REPLACE VIEW pbi."PnLBBUD Columns" AS
SELECT
    sort_order AS "SortOrder",
    display_name AS "DisplayName"
FROM (
    VALUES
        (1, 'Y2026'),
        (2, '%/Rev'),
        (3, '%/Exp'),
        (4, 'Total'),
        (6, 'Jan'),
        (7, 'Feb'),
        (8, 'Mar'),
        (9, 'Apr'),
        (10, 'May'),
        (11, 'Jun'),
        (12, 'Jul'),
        (13, 'Aug'),
        (14, 'Sep'),
        (15, 'Oct'),
        (16, 'Nov'),
        (17, 'Dec')
) AS columns_data(sort_order, display_name);

CREATE OR REPLACE VIEW pbi."Dim_BU_Extended" AS
SELECT
    '0'::text AS "BU_Key",
    ''::text AS "BU_Name",
    0::int AS "SortOrder",
    true AS "IsTotal"
UNION ALL
SELECT
    COALESCE(
        NULLIF(
            UPPER(BTRIM(REGEXP_REPLACE(REPLACE(bu_key, CHR(160), ' '), '[[:space:]]+', ' ', 'g'))),
            ''
        ),
        UPPER(BTRIM(REGEXP_REPLACE(REPLACE(COALESCE(bu, ''), CHR(160), ' '), '[[:space:]]+', ' ', 'g')))
    ) AS "BU_Key",
    bu AS "BU_Name",
    bu_order AS "SortOrder",
    false AS "IsTotal"
FROM pbi_stg.dim_bu;

CREATE OR REPLACE VIEW pbi."AccessMap_PNL_BU_DETAIL" AS
SELECT DISTINCT
    access_code::text AS "AccessCode",
    UPPER(BTRIM(REGEXP_REPLACE(REPLACE(COALESCE(bu, ''), CHR(160), ' '), '[[:space:]]+', ' ', 'g'))) AS "BU_Key"
FROM pbi_stg.access_map
WHERE is_active = 1
  AND UPPER(COALESCE(page_scope, '')) LIKE '%PNL_BU_DETAIL%';
