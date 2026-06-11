-- Create raw manifest and canonical staging tables.
-- These tables are empty DDL targets only; no Excel transform/load happens here.

CREATE TABLE IF NOT EXISTS pbi_raw.file_manifest (
    file_id BIGSERIAL PRIMARY KEY,
    file_name TEXT NOT NULL,
    file_path TEXT,
    file_type TEXT,
    report_year INT,
    report_month INT,
    version_text TEXT,
    file_size BIGINT,
    file_hash TEXT,
    is_latest_financial_report BOOLEAN DEFAULT FALSE,
    loaded_at TIMESTAMPTZ DEFAULT now()
);

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM pg_constraint
        WHERE conname = 'file_manifest_file_name_key'
          AND conrelid = 'pbi_raw.file_manifest'::regclass
    ) THEN
        ALTER TABLE pbi_raw.file_manifest
            ADD CONSTRAINT file_manifest_file_name_key UNIQUE (file_name);
    END IF;
END
$$;

CREATE TABLE IF NOT EXISTS pbi_stg.fact_revenue (
    source_name TEXT,
    bu TEXT,
    month_no INT,
    month_name TEXT,
    revenue NUMERIC,
    report_date DATE,
    report_year INT,
    report_month INT,
    revenue_block TEXT
);

CREATE TABLE IF NOT EXISTS pbi_stg.raw_data_revenue (
    source_name TEXT,
    bu TEXT,
    month_no INT,
    month_name TEXT,
    revenue NUMERIC,
    report_date DATE,
    report_year INT,
    report_month INT,
    revenue_block TEXT
);

CREATE TABLE IF NOT EXISTS pbi_stg.fact_expense (
    source_name TEXT,
    ngay_hach_toan TEXT,
    dien_giai TEXT,
    phat_sinh_no NUMERIC,
    phat_sinh_co NUMERIC,
    bu TEXT,
    cost_center TEXT,
    cost_items TEXT,
    report_date DATE,
    report_year INT,
    report_month INT
);

CREATE TABLE IF NOT EXISTS pbi_stg.fact_headcount (
    source_name TEXT,
    cost_center TEXT,
    bu TEXT,
    mm NUMERIC,
    report_year INT,
    report_month INT,
    report_date DATE,
    center_order INT
);

CREATE TABLE IF NOT EXISTS pbi_stg.frbi_finance (
    bu TEXT,
    revenue NUMERIC,
    phat_sinh_no NUMERIC,
    phat_sinh_co NUMERIC,
    mm NUMERIC,
    report_date DATE,
    join_key TEXT
);

CREATE TABLE IF NOT EXISTS pbi_stg.pnlbbu_finance (
    bu TEXT,
    revenue NUMERIC,
    phat_sinh_no NUMERIC,
    phat_sinh_co NUMERIC,
    mm NUMERIC,
    report_date DATE,
    join_key TEXT
);

CREATE TABLE IF NOT EXISTS pbi_stg.data_plan (
    y_2026 TEXT,
    service TEXT,
    company TEXT,
    khoi TEXT,
    department TEXT,
    department_raw TEXT,
    khoi_mapped TEXT,
    exp_rev_bo_phan NUMERIC,
    pnl_bo_phan_bod_review NUMERIC,
    exp_rev_total NUMERIC,
    exp_m_vnd NUMERIC,
    rev_m_vnd NUMERIC,
    pnl_y2025 NUMERIC,
    diff_vs_2024 NUMERIC
);

CREATE TABLE IF NOT EXISTS pbi_stg.data_y25 (
    metric TEXT,
    y2025 NUMERIC,
    pnl_actual NUMERIC,
    pnl_2024 NUMERIC,
    plan_y_2025 NUMERIC,
    pnl_plan_worst NUMERIC,
    pct_exp NUMERIC,
    pnl_plan_y25_base NUMERIC,
    month_name TEXT,
    value NUMERIC,
    month_no INT,
    year INT,
    date DATE
);

CREATE TABLE IF NOT EXISTS pbi_stg.data_plan_2026_summary (
    date DATE,
    year INT,
    month_no INT,
    plan_rev_month NUMERIC,
    plan_rev_ytd NUMERIC,
    plan_pnl_month NUMERIC,
    plan_pnl_ytd NUMERIC
);

CREATE TABLE IF NOT EXISTS pbi_stg.dim_bu (
    bu TEXT,
    center TEXT,
    bu_order INT,
    khoi TEXT,
    center_for_pnl_cal TEXT,
    bu_key TEXT
);

COMMENT ON COLUMN pbi_stg.dim_bu.bu_key IS
    'Expected to be uppercase/trimmed BU with non-breaking spaces normalized for Dim_BU[BU_Key] compatibility.';

CREATE TABLE IF NOT EXISTS pbi_stg.dim_center (
    khoi TEXT,
    khoi_order INT
);

CREATE TABLE IF NOT EXISTS pbi_stg.dim_frbi_mapping (
    level_1 TEXT,
    level_2 TEXT,
    level_3 TEXT,
    level_4 TEXT,
    level1_order TEXT,
    level2_order TEXT,
    level3_order TEXT,
    level4_order TEXT,
    join_key TEXT
);

CREATE TABLE IF NOT EXISTS pbi_stg.dim_pnlbbu_mapping (
    level_1 TEXT,
    level_2 TEXT,
    level_3 TEXT,
    level_4 TEXT,
    level1_order TEXT,
    level2_order TEXT,
    level3_order TEXT,
    level4_order TEXT,
    join_key TEXT
);

CREATE TABLE IF NOT EXISTS pbi_stg.access_code (
    access_code TEXT,
    is_admin INT,
    is_active INT
);

CREATE TABLE IF NOT EXISTS pbi_stg.access_map (
    access_code TEXT,
    bu TEXT,
    page_scope TEXT,
    is_active INT
);
