-- Relationship and filter indexes for staging tables.
-- Idempotent and safe to run multiple times.

CREATE INDEX IF NOT EXISTS idx_file_manifest_file_name
    ON pbi_raw.file_manifest (file_name);

CREATE INDEX IF NOT EXISTS idx_fact_revenue_bu
    ON pbi_stg.fact_revenue (bu);

CREATE INDEX IF NOT EXISTS idx_fact_revenue_report_date
    ON pbi_stg.fact_revenue (report_date);

CREATE INDEX IF NOT EXISTS idx_fact_expense_bu
    ON pbi_stg.fact_expense (bu);

CREATE INDEX IF NOT EXISTS idx_fact_expense_report_date
    ON pbi_stg.fact_expense (report_date);

CREATE INDEX IF NOT EXISTS idx_fact_headcount_bu
    ON pbi_stg.fact_headcount (bu);

CREATE INDEX IF NOT EXISTS idx_fact_headcount_report_date
    ON pbi_stg.fact_headcount (report_date);

CREATE INDEX IF NOT EXISTS idx_frbi_finance_bu
    ON pbi_stg.frbi_finance (bu);

CREATE INDEX IF NOT EXISTS idx_frbi_finance_report_date
    ON pbi_stg.frbi_finance (report_date);

CREATE INDEX IF NOT EXISTS idx_frbi_finance_join_key
    ON pbi_stg.frbi_finance (join_key);

CREATE INDEX IF NOT EXISTS idx_pnlbbu_finance_bu
    ON pbi_stg.pnlbbu_finance (bu);

CREATE INDEX IF NOT EXISTS idx_pnlbbu_finance_report_date
    ON pbi_stg.pnlbbu_finance (report_date);

CREATE INDEX IF NOT EXISTS idx_pnlbbu_finance_join_key
    ON pbi_stg.pnlbbu_finance (join_key);

CREATE INDEX IF NOT EXISTS idx_dim_bu_bu
    ON pbi_stg.dim_bu (bu);

CREATE INDEX IF NOT EXISTS idx_dim_bu_bu_key
    ON pbi_stg.dim_bu (bu_key);

CREATE INDEX IF NOT EXISTS idx_dim_frbi_mapping_join_key
    ON pbi_stg.dim_frbi_mapping (join_key);

CREATE INDEX IF NOT EXISTS idx_dim_pnlbbu_mapping_join_key
    ON pbi_stg.dim_pnlbbu_mapping (join_key);

CREATE INDEX IF NOT EXISTS idx_access_code_access_code
    ON pbi_stg.access_code (access_code);

CREATE INDEX IF NOT EXISTS idx_access_map_access_code
    ON pbi_stg.access_map (access_code);

CREATE INDEX IF NOT EXISTS idx_access_map_bu
    ON pbi_stg.access_map (bu);
