#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Database helpers for applying DDL and loading staging tables."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Iterable

import pandas as pd
from dotenv import load_dotenv


TRUNCATE_TABLES = [
    "pbi_raw.file_manifest",
    "pbi_stg.fact_revenue",
    "pbi_stg.raw_data_revenue",
    "pbi_stg.fact_expense",
    "pbi_stg.fact_headcount",
    "pbi_stg.frbi_finance",
    "pbi_stg.pnlbbu_finance",
    "pbi_stg.data_plan",
    "pbi_stg.data_y25",
    "pbi_stg.data_plan_2026_summary",
    "pbi_stg.dim_bu",
    "pbi_stg.dim_center",
    "pbi_stg.dim_frbi_mapping",
    "pbi_stg.dim_pnlbbu_mapping",
    "pbi_stg.access_code",
    "pbi_stg.access_map",
]


def database_url() -> str:
    load_dotenv()
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = os.getenv("POSTGRES_PORT", "5433")
    db = os.getenv("POSTGRES_DB", "pbi_test")
    user = os.getenv("POSTGRES_USER", "pbi_user")
    password = os.getenv("POSTGRES_PASSWORD")
    if not password:
        raise RuntimeError("POSTGRES_PASSWORD is required in .env for database load.")
    return f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"


def create_engine_from_env():
    from sqlalchemy import create_engine

    return create_engine(database_url(), future=True)


def apply_migrations(engine, migration_paths: Iterable[Path]) -> None:
    from sqlalchemy import text

    with engine.begin() as conn:
        for path in migration_paths:
            conn.execute(text(path.read_text(encoding="utf-8")))


def truncate_for_full_refresh(engine) -> None:
    from sqlalchemy import text

    tables = ", ".join(TRUNCATE_TABLES)
    with engine.begin() as conn:
        conn.execute(text(f"TRUNCATE TABLE {tables} RESTART IDENTITY;"))


def load_dataframe(engine, full_table_name: str, df: pd.DataFrame) -> None:
    schema, table = full_table_name.split(".", 1)
    df.to_sql(table, engine, schema=schema, if_exists="append", index=False, method="multi", chunksize=5000)


def validation_counts(engine) -> dict[str, int]:
    from sqlalchemy import text

    with engine.connect() as conn:
        return {
            "staging_tables": conn.execute(
                text(
                    "SELECT count(*) FROM information_schema.tables "
                    "WHERE table_schema='pbi_stg' AND table_type='BASE TABLE'"
                )
            ).scalar_one(),
            "pbi_views": conn.execute(
                text("SELECT count(*) FROM information_schema.views WHERE table_schema='pbi'")
            ).scalar_one(),
        }
