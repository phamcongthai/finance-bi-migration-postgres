-- Create schemas used by the Power BI to PostgreSQL migration.
-- Idempotent and safe to run multiple times.

CREATE SCHEMA IF NOT EXISTS pbi_raw;
CREATE SCHEMA IF NOT EXISTS pbi_stg;
CREATE SCHEMA IF NOT EXISTS pbi;
