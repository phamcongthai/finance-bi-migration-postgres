# Power BI Validation Checklist

## Before Switching Source

- [ ] Work on a backup/copy of the PBIX.
- [ ] Docker container `pbi-postgres-test` is running.
- [ ] PostgreSQL load validation is PASS in `reports/db_load_validation.md`.
- [ ] Do not edit DAX measures.
- [ ] Do not rename model tables.
- [ ] Do not rename model columns.
- [ ] Do not import duplicate DAX calculated tables by default.

## After Switching Each Query

- [ ] Query refreshes successfully.
- [ ] Query name remains unchanged.
- [ ] Expected columns are still present.
- [ ] Column names keep the same case and accents.
- [ ] Data types look reasonable.
- [ ] No new duplicate table is created.

## After Apply Changes

- [ ] Relationships are still present.
- [ ] Measures do not report errors.
- [ ] Visuals are not unexpectedly blank.
- [ ] Slicers still filter the expected visuals.
- [ ] Refresh works from Power BI Desktop.

## Numeric Checks

- [ ] `Fact_Revenue` row count = 65
- [ ] `Fact_Expense` row count = 10337
- [ ] `Fact_Headcount` row count = 560
- [ ] `FRBI_Finance` row count = 10927
- [ ] `PnLBBU_Finance` row count = 10927
- [ ] Total revenue = 88886.0
- [ ] Total debit = 102934043143.0
- [ ] Total credit = 3244222371.0
- [ ] Total MM = 687.0

## Semantic Checks

- [ ] FRBI unmatched join_key = 0
- [ ] PnLBBU unmatched join_key = 0
- [ ] unmatched BU = 0
- [ ] PnL matrix renders correctly.
- [ ] Visuals using `FRBI_Finance` render correctly.
- [ ] Visuals using `PnLBBU_Finance` render correctly.
- [ ] BU slicer works.
- [ ] Date slicer works.

## Access/Security Checks

- [ ] `AccessCode` row count = 13
- [ ] `AccessMap` row count = 40
- [ ] `AccessMap_PNL_BU_DETAIL` row count = 38
- [ ] Access/security visual renders correctly.
- [ ] Test at least one admin access code.
- [ ] Test at least one non-admin access code.
