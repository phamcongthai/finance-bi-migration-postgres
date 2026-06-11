# Load Summary

- Dry run: False
- Excel files: 10
- Financial reports: 5
- Latest financial report: `Financial report YTD 2026.05 v0.2.xlsx`
- Warning count: 0
- FRBI unmatched join_key count: 0
- PnLBBU unmatched join_key count before Headcount fix: 3
- PnLBBU unmatched join_key count: 0
- Unmatched BU count: 0

## Row Counts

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

## Totals

- `revenue`: 88886.0
- `phat_sinh_no`: 102934043143.0
- `phat_sinh_co`: 3244222371.0
- `mm`: 687.0

## Data Exp Column Mappings

- `Financial report YTD 2026.01 v1.1.xlsx`: `ngay_hach_toan` <- `Ngày hạch toán`
- `Financial report YTD 2026.01 v1.1.xlsx`: `dien_giai` <- `Diễn giải (SVC)`
- `Financial report YTD 2026.01 v1.1.xlsx`: `phat_sinh_no` <- `Phát sinh Nợ.1`
- `Financial report YTD 2026.01 v1.1.xlsx`: `phat_sinh_co` <- `Phát sinh Có.1`
- `Financial report YTD 2026.01 v1.1.xlsx`: `bu` <- `BU`
- `Financial report YTD 2026.01 v1.1.xlsx`: `cost_center` <- `Cost center`
- `Financial report YTD 2026.01 v1.1.xlsx`: `cost_items` <- `Cost items`
- `Financial report YTD 2026.02 v1.1.xlsx`: `ngay_hach_toan` <- `Ngày hạch toán`
- `Financial report YTD 2026.02 v1.1.xlsx`: `dien_giai` <- `Diễn giải (SVC)`
- `Financial report YTD 2026.02 v1.1.xlsx`: `phat_sinh_no` <- `Phát sinh Nợ.1`
- `Financial report YTD 2026.02 v1.1.xlsx`: `phat_sinh_co` <- `Phát sinh Có.1`
- `Financial report YTD 2026.02 v1.1.xlsx`: `bu` <- `BU`
- `Financial report YTD 2026.02 v1.1.xlsx`: `cost_center` <- `Cost center`
- `Financial report YTD 2026.02 v1.1.xlsx`: `cost_items` <- `Cost items`
- `Financial report YTD 2026.03 v1.1.xlsx`: `ngay_hach_toan` <- `Ngày hạch toán`
- `Financial report YTD 2026.03 v1.1.xlsx`: `dien_giai` <- `Diễn giải (SVC)`
- `Financial report YTD 2026.03 v1.1.xlsx`: `phat_sinh_no` <- `Phát sinh Nợ.1`
- `Financial report YTD 2026.03 v1.1.xlsx`: `phat_sinh_co` <- `Phát sinh Có.1`
- `Financial report YTD 2026.03 v1.1.xlsx`: `bu` <- `BU`
- `Financial report YTD 2026.03 v1.1.xlsx`: `cost_center` <- `Cost center`
- `Financial report YTD 2026.03 v1.1.xlsx`: `cost_items` <- `Cost items`
- `Financial report YTD 2026.04 v1.1.xlsx`: `ngay_hach_toan` <- `Ngày hạch toán`
- `Financial report YTD 2026.04 v1.1.xlsx`: `dien_giai` <- `Diễn giải (SVC)`
- `Financial report YTD 2026.04 v1.1.xlsx`: `phat_sinh_no` <- `Phát sinh Nợ.1`
- `Financial report YTD 2026.04 v1.1.xlsx`: `phat_sinh_co` <- `Phát sinh Có.1`
- `Financial report YTD 2026.04 v1.1.xlsx`: `bu` <- `BU`
- `Financial report YTD 2026.04 v1.1.xlsx`: `cost_center` <- `Cost center`
- `Financial report YTD 2026.04 v1.1.xlsx`: `cost_items` <- `Cost items`
- `Financial report YTD 2026.05 v0.2.xlsx`: `ngay_hach_toan` <- `Ngày hạch toán`
- `Financial report YTD 2026.05 v0.2.xlsx`: `dien_giai` <- `Diễn giải (SVC)`
- `Financial report YTD 2026.05 v0.2.xlsx`: `phat_sinh_no` <- `Phát sinh Nợ.1`
- `Financial report YTD 2026.05 v0.2.xlsx`: `phat_sinh_co` <- `Phát sinh Có.1`
- `Financial report YTD 2026.05 v0.2.xlsx`: `bu` <- `BU`
- `Financial report YTD 2026.05 v0.2.xlsx`: `cost_center` <- `Cost center`
- `Financial report YTD 2026.05 v0.2.xlsx`: `cost_items` <- `Cost items`

## Warnings

- None

## Unmatched Join Keys

- PnLBBU before Headcount fix: HC_Delivery, HC_Sale, HC_Support
- FRBI: None
- PnLBBU: None

## PnLBBU Headcount Join Key Debug

- Old logic: HC_ + first non-empty of Level 2, Level 3
- New logic: HC_ + deepest populated mapping level: Level 4, else Level 3, else Level 2
- Finance HC keys: HC_Delivery, HC_Intern, HC_Sale, HC_Support

| Level 1 | Level 2 | Level 3 | Level 4 | Old join_key | New join_key |
| --- | --- | --- | --- | --- | --- |
| Headcount | Total MM | Delivery |  | HC_Total MM | HC_Delivery |
| Headcount | Total MM | Sale |  | HC_Total MM | HC_Sale |
| Headcount | Total MM | Support |  | HC_Total MM | HC_Support |
| Headcount | Intern | Intern |  | HC_Intern | HC_Intern |

## Unmatched BU

None