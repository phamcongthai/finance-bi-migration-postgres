-- Validation queries for migration DDL.

SELECT schema_name
FROM information_schema.schemata
WHERE schema_name IN ('pbi_raw', 'pbi_stg', 'pbi')
ORDER BY schema_name;

SELECT table_schema, table_name
FROM information_schema.tables
WHERE table_schema = 'pbi_stg'
  AND table_type = 'BASE TABLE'
ORDER BY table_name;

SELECT table_schema, table_name
FROM information_schema.views
WHERE table_schema = 'pbi'
ORDER BY table_name;

SELECT table_schema, table_name, column_name, ordinal_position, data_type
FROM information_schema.columns
WHERE table_schema = 'pbi'
  AND table_name IN ('Fact_Revenue', 'Fact_Expense', 'FRBI_Finance', 'PnLBBU_Finance', 'Dim_BU')
ORDER BY table_name, ordinal_position;
