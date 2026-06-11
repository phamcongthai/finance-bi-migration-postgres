# Power BI Source Switch Guide

This guide explains how to switch the Power BI Desktop source from SharePoint/Excel to the PostgreSQL test database views in schema `pbi`.

Do this on a copy of the PBIX first. Do not edit DAX measures, relationships, table names, or column names unless a later validation step explicitly requires it.

## Current DB Validation Status

- PostgreSQL test DB is loaded and validated.
- Validation report: `reports/db_load_validation.md`
- Column validation: PASS.
- FRBI unmatched join_key: 0.
- PnLBBU unmatched join_key: 0.
- Unmatched BU: 0.

Main row counts:

- `pbi."Fact_Revenue"`: 65
- `pbi."Fact_Expense"`: 10337
- `pbi."Fact_Headcount"`: 560
- `pbi."FRBI_Finance"`: 10927
- `pbi."PnLBBU_Finance"`: 10927
- `pbi."Dim_BU"`: 28
- `pbi."AccessCode"`: 13
- `pbi."AccessMap"`: 40

Main totals:

- Total Revenue: 88886.0
- Total Expense Debit: 102934043143.0
- Total Expense Credit: 3244222371.0
- Total MM: 687.0

## A. Migration Principles

- Do not delete old queries.
- Do not delete tables in the model.
- Do not rename tables in Power BI.
- Do not rename columns in Power BI.
- Prefer changing only the `Source` step in Power Query, or replacing the full M query carefully with the matching snippet.
- Work on a copy of the PBIX first.
- Keep Import mode for now. Do not switch to DirectQuery in this step.
- After each group of tables, refresh and check visuals before moving on.
- Keep query/table names unchanged so existing measures and relationships continue to bind.

## B. PostgreSQL Test Connection

- Host: `localhost`
- Port: `5433`
- Database: `pbi_test`
- Schema: `pbi`
- Username: `pbi_user`
- Password: use the value from `.env`; do not write the real password in docs, screenshots, or reports.

In Power Query, use:

```powerquery
PostgreSQL.Database(
    "localhost:5433",
    "pbi_test",
    [CreateNavigationProperties = false]
)
```

## C. Queries To Switch To PostgreSQL Views

Use the snippets in `powerbi/m_queries/`.

| Power BI query/table | PostgreSQL view |
| --- | --- |
| `Fact_Revenue` | `pbi."Fact_Revenue"` |
| `Fact_Expense` | `pbi."Fact_Expense"` |
| `Fact_Headcount` | `pbi."Fact_Headcount"` |
| `Raw_Data_Revenue` | `pbi."Raw_Data_Revenue"` |
| `FRBI_Finance` | `pbi."FRBI_Finance"` |
| `PnLBBU_Finance` | `pbi."PnLBBU_Finance"` |
| `Data_Plan` | `pbi."Data_Plan"` |
| `Data_Y25` | `pbi."Data_Y25"` |
| `Data_Plan_2026_Summary` | `pbi."Data_Plan_2026_Summary"` |
| `Dim_BU` | `pbi."Dim_BU"` |
| `Dim_Center` | `pbi."Dim_Center"` |
| `Dim_FRBI_Mapping` | `pbi."Dim_FRBI_Mapping"` |
| `Dim_PnLBBU_Mapping` | `pbi."Dim_PnLBBU_Mapping"` |
| `AccessCode` | `pbi."AccessCode"` |
| `AccessMap` | `pbi."AccessMap"` |

## D. DAX Calculated Tables To Keep For Now

Keep these as existing DAX calculated tables in Power BI for the first source switch:

- `Dim_Date`
- `Dim_BU_Extended`
- `AccessMap_PNL_BU_DETAIL`
- `PnLBBUD Columns`

PostgreSQL fallback/test views exist for these objects:

- `pbi."Dim_Date"`
- `pbi."Dim_BU_Extended"`
- `pbi."AccessMap_PNL_BU_DETAIL"`
- `pbi."PnLBBUD Columns"`

Do not import duplicates by default. If the current PBIX already uses these as calculated tables, importing duplicate tables can shift relationships, break measure references, or create ambiguous model behavior. Use the PostgreSQL fallback views only for controlled comparison or a later migration step.

## E. Power BI Desktop Procedure

1. Open a copy of the PBIX.
2. Go to **Transform data**.
3. Select one query, for example `Fact_Revenue`.
4. Open **Advanced Editor**.
5. Replace the query with the matching `.pq` snippet from `powerbi/m_queries/`.
6. Confirm the query name stays unchanged.
7. Check that column names stay unchanged.
8. Apply changes.
9. Refresh.
10. Check relationships.
11. Check measures and visuals.
12. Repeat for the next query.

Recommended order:

1. Dimension/mapping/access tables: `Dim_BU`, `Dim_Center`, `Dim_FRBI_Mapping`, `Dim_PnLBBU_Mapping`, `AccessCode`, `AccessMap`
2. Core facts: `Fact_Revenue`, `Fact_Expense`, `Fact_Headcount`, `Raw_Data_Revenue`
3. Finance tables: `FRBI_Finance`, `PnLBBU_Finance`
4. Plan/year tables: `Data_Plan`, `Data_Y25`, `Data_Plan_2026_Summary`

## F. Validation Checklist After Source Switch

- Row count for main tables matches `docs/powerbi_validation_checklist.md`.
- Total Revenue matches `88886.0`.
- Total Expense Debit matches `102934043143.0`.
- Total Expense Credit matches `3244222371.0`.
- Total MM matches `687.0`.
- PnL matrix still renders.
- Access code/security visuals still render.
- Conditional formatting still behaves as expected.
- BU slicers still work.
- Date slicers still work.
- Visuals based on `FRBI_Finance` still work.
- Visuals based on `PnLBBU_Finance` still work.

For SQL comparison numbers, use `db/migrations/998_powerbi_comparison_queries.sql`.
