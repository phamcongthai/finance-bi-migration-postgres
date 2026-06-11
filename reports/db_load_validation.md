# DB Load Validation

- Status: db_load_validation_complete
- Docker/PostgreSQL: running and ready
- DDL applied: yes
- Load executed: yes
- Column validation pass: True
- Ready for Power BI test source: True

## Staging Row Counts

- `pbi_raw.file_manifest`: 10
- `pbi_stg.fact_revenue`: 65
- `pbi_stg.raw_data_revenue`: 156
- `pbi_stg.fact_expense`: 10337
- `pbi_stg.fact_headcount`: 560
- `pbi_stg.frbi_finance`: 10927
- `pbi_stg.pnlbbu_finance`: 10927
- `pbi_stg.data_plan`: 29
- `pbi_stg.data_y25`: 1068
- `pbi_stg.data_plan_2026_summary`: 12
- `pbi_stg.dim_bu`: 28
- `pbi_stg.dim_center`: 4
- `pbi_stg.dim_frbi_mapping`: 51
- `pbi_stg.dim_pnlbbu_mapping`: 69
- `pbi_stg.access_code`: 13
- `pbi_stg.access_map`: 40

## View Row Counts

- `pbi."Fact_Revenue"`: 65
- `pbi."Fact_Expense"`: 10337
- `pbi."Fact_Headcount"`: 560
- `pbi."FRBI_Finance"`: 10927
- `pbi."PnLBBU_Finance"`: 10927
- `pbi."Dim_BU"`: 28
- `pbi."Dim_FRBI_Mapping"`: 51
- `pbi."Dim_PnLBBU_Mapping"`: 69
- `pbi."AccessCode"`: 13
- `pbi."AccessMap"`: 40
- `pbi."Data_Plan"`: 29
- `pbi."Data_Y25"`: 1068
- `pbi."Data_Plan_2026_Summary"`: 12
- `pbi."Dim_Date"`: 27029
- `pbi."PnLBBUD Columns"`: 16
- `pbi."Dim_BU_Extended"`: 29
- `pbi."AccessMap_PNL_BU_DETAIL"`: 38

## Totals

- `fact_revenue_revenue`: 88886.0
- `fact_expense_debit`: 102934043143.0
- `fact_expense_credit`: 3244222371.0
- `fact_headcount_mm`: 687.0
- `frbi_finance_revenue`: 49541.0
- `pnlbbu_finance_revenue`: 49541.0

## Join Key Validation

- FRBI null join_key count: 0
- PnLBBU null join_key count: 0
- FRBI unmatched join_key count: 0
- PnLBBU unmatched join_key count: 0
- FRBI unmatched values: None
- PnLBBU unmatched values: None

## BU Validation

- Unmatched BU count: 0
- Unmatched BU values: None

## Column Validation

- `pbi."Fact_Revenue"`: PASS
- `pbi."Fact_Expense"`: PASS
- `pbi."Fact_Headcount"`: PASS
- `pbi."FRBI_Finance"`: PASS
- `pbi."PnLBBU_Finance"`: PASS
- `pbi."Dim_BU"`: PASS
- `pbi."AccessCode"`: PASS
- `pbi."AccessMap"`: PASS
- `pbi."Dim_FRBI_Mapping"`: PASS
- `pbi."Dim_PnLBBU_Mapping"`: PASS

## Notes

- No file in `Data/` was modified.
- No Power BI source or measure was changed.
- Migration 003 now drops/recreates views only, to repair previously created mojibake view aliases.