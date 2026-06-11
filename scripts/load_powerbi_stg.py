#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Transform Power BI Excel inputs and load PostgreSQL staging tables."""

from __future__ import annotations

import argparse
import json
import sys
import warnings as py_warnings
from pathlib import Path
from typing import Any

import pandas as pd
from openpyxl import load_workbook

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import db_utils
from transform_utils import (
    MONTHS,
    MONTH_NO,
    REV_BU,
    ExcelFileInfo,
    bu_key,
    center_for_pnl_cal,
    center_order,
    clean_dataframe_text,
    clean_text,
    data_plan_khoi,
    discover_excel_files,
    header_columns,
    khoi_from_center,
    khoi_order,
    manifest_dataframe,
    mapping_join_key,
    month_report_date,
    normalize_key,
    read_sheet,
    resolve_column,
    revenue_block_finance,
    revenue_block_main,
    select_required_columns,
    split_department,
    to_numeric,
)


TABLE_ORDER = [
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


def empty_frame(columns: list[str]) -> pd.DataFrame:
    return pd.DataFrame(columns=columns)


def latest_financial(files: list[ExcelFileInfo]) -> ExcelFileInfo | None:
    candidates = [item for item in files if item.file_type == "financial_report_ytd" and item.snapshot_key]
    return max(candidates, key=lambda item: item.snapshot_key) if candidates else None


def financial_files(files: list[ExcelFileInfo]) -> list[ExcelFileInfo]:
    return sorted(
        [item for item in files if item.file_type == "financial_report_ytd" and item.snapshot_key],
        key=lambda item: item.snapshot_key or 0,
    )


def transform_revenue(latest: ExcelFileInfo | None, warnings: list[str]) -> tuple[pd.DataFrame, pd.DataFrame]:
    cols = ["source_name", "bu", "month_no", "month_name", "revenue", "report_date", "report_year", "report_month", "revenue_block"]
    if latest is None:
        warnings.append("No latest financial report found; revenue tables left empty.")
        return empty_frame(cols), empty_frame(cols)
    try:
        df = read_sheet(latest.path, "Data Rev", header=2)
    except Exception as exc:
        warnings.append(f"{latest.file_name} / Data Rev: failed to read sheet: {exc}")
        return empty_frame(cols), empty_frame(cols)

    missing = [col for col in ["Items", "Unit", *MONTHS] if col not in df.columns]
    if missing:
        warnings.append(f"{latest.file_name} / Data Rev: missing columns: {', '.join(missing)}")
        return empty_frame(cols), empty_frame(cols)

    df = df[["Items", "Unit", *MONTHS]].iloc[:-1].copy()
    df["Items"] = df["Items"].map(clean_text)
    df = df[df["Items"].isin(REV_BU)]
    df = df.drop(columns=["Unit"])
    df = df.melt(id_vars=["Items"], value_vars=MONTHS, var_name="month_name", value_name="revenue")
    df["source_name"] = latest.file_name
    df["bu"] = df["Items"].replace({"DDX": "DX"}).map(clean_text)
    df["month_no"] = df["month_name"].map(MONTH_NO)
    df["revenue"] = to_numeric(df["revenue"])
    df["report_year"] = latest.report_year
    df["report_month"] = latest.report_month
    df["report_date"] = pd.to_datetime(dict(year=df["report_year"], month=df["month_no"], day=1)).dt.date
    df["revenue_block"] = df["bu"].map(revenue_block_main)
    out = df[cols].copy()
    active = out[out["month_no"] <= int(latest.report_month or 0)].copy()
    return active.reset_index(drop=True), out.reset_index(drop=True)


def expense_usecols(path: Path) -> tuple[list[int], dict[str, str], list[str]]:
    cols = header_columns(path, "Data exp", header=2)
    warnings: list[str] = []
    mappings: dict[str, str] = {}
    spec = {
        "ngay_hach_toan": {"candidates": ["Ngày hạch toán"]},
        "dien_giai": {"candidates": ["Diễn giải (SVC)"]},
        "phat_sinh_no": {"candidates": ["Phát sinh Nợ_1", "Phát sinh Nợ.1"], "contains_any": ["phat sinh no"], "prefer_last": True},
        "phat_sinh_co": {"candidates": ["Phát sinh Có_2", "Phát sinh Có.1"], "contains_any": ["phat sinh co"], "prefer_last": True},
        "bu": {"candidates": ["BU"]},
        "cost_center": {"candidates": ["Cost center"]},
        "cost_items": {"candidates": ["Cost items"]},
    }
    indices: list[int] = []
    for target, rule in spec.items():
        actual = resolve_column(cols, rule["candidates"], rule.get("contains_any"), rule.get("prefer_last", False))
        if actual is None:
            warnings.append(f"Data exp: missing required column for {target}.")
            continue
        mappings[target] = str(actual)
        indices.append(cols.index(actual))
    return indices, mappings, warnings


def read_expense_sheet_fast(path: Path, mapping: dict[str, str], blank_stop: int = 2000) -> pd.DataFrame:
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        sheet = workbook["Data exp"]
        headers = [cell for cell in next(sheet.iter_rows(min_row=3, max_row=3, values_only=True))]
        selected_indices: dict[str, int] = {}
        used_indices: set[int] = set()
        for target, actual in mapping.items():
            if target in {"phat_sinh_no", "phat_sinh_co"}:
                token = "phat sinh no" if target == "phat_sinh_no" else "phat sinh co"
                matches = [idx for idx, value in enumerate(headers) if token in normalize_key(value)]
            else:
                matches = [
                    idx
                    for idx, value in enumerate(headers)
                    if str(value) == actual and idx not in used_indices
                ]
            if not matches:
                raise ValueError(f"Could not locate mapped column {actual!r} for {target}.")
            selected_indices[target] = matches[-1] if target in {"phat_sinh_no", "phat_sinh_co"} else matches[0]
            used_indices.add(selected_indices[target])

        max_idx = max(selected_indices.values())
        records: list[dict[str, Any]] = []
        blank_count = 0
        seen_data = False
        for row in sheet.iter_rows(min_row=4, values_only=True):
            values = list(row)
            selected = {
                target: values[idx] if idx < len(values) else None
                for target, idx in selected_indices.items()
            }
            core_blank = all(clean_text(selected.get(target)) is None for target in ["bu", "cost_center", "cost_items"])
            no_amount = (
                pd.to_numeric(pd.Series([selected.get("phat_sinh_no")]), errors="coerce").fillna(0).iloc[0] == 0
                and pd.to_numeric(pd.Series([selected.get("phat_sinh_co")]), errors="coerce").fillna(0).iloc[0] == 0
            )
            if core_blank or no_amount:
                if seen_data:
                    blank_count += 1
                    if blank_count >= blank_stop:
                        break
                continue
            if len(values) <= max_idx:
                continue
            seen_data = True
            blank_count = 0
            records.append(selected)
        return pd.DataFrame.from_records(records, columns=list(mapping.keys()))
    finally:
        workbook.close()


def transform_expense(files: list[ExcelFileInfo], warnings: list[str], mappings: list[dict[str, str]]) -> pd.DataFrame:
    out_cols = ["source_name", "ngay_hach_toan", "dien_giai", "phat_sinh_no", "phat_sinh_co", "bu", "cost_center", "cost_items", "report_date", "report_year", "report_month"]
    frames: list[pd.DataFrame] = []
    for info in financial_files(files):
        try:
            usecols, mapping, map_warnings = expense_usecols(info.path)
        except Exception as exc:
            warnings.append(f"{info.file_name} / Data exp: failed to inspect columns: {exc}")
            continue
        if map_warnings:
            warnings.extend(f"{info.file_name} / {msg}" for msg in map_warnings)
            continue
        for target, actual in mapping.items():
            mappings.append({"file_name": info.file_name, "sheet_name": "Data exp", "target_column": target, "actual_column": actual})
        try:
            df = read_expense_sheet_fast(info.path, mapping)
        except Exception as exc:
            warnings.append(f"{info.file_name} / Data exp: failed to read sheet: {exc}")
            continue
        for column in out_cols:
            if column not in df.columns:
                df[column] = None
        df["source_name"] = info.file_name
        clean_dataframe_text(df, ["ngay_hach_toan", "dien_giai", "bu", "cost_center", "cost_items"])
        df["phat_sinh_no"] = to_numeric(df["phat_sinh_no"])
        df["phat_sinh_co"] = to_numeric(df["phat_sinh_co"])
        df = df[df["bu"].notna() & df["cost_center"].notna() & df["cost_items"].notna()]
        df = df[(df["phat_sinh_no"] != 0) | (df["phat_sinh_co"] != 0)]
        df["report_year"] = info.report_year
        df["report_month"] = info.report_month
        report_date = month_report_date(info.report_year, info.report_month)
        df["report_date"] = report_date.date() if report_date is not None else None
        if not df.empty:
            frames.append(df[out_cols])
    return pd.concat(frames, ignore_index=True) if frames else empty_frame(out_cols)


def transform_headcount(files: list[ExcelFileInfo], warnings: list[str]) -> pd.DataFrame:
    out_cols = ["source_name", "cost_center", "bu", "mm", "report_year", "report_month", "report_date", "center_order"]
    frames: list[pd.DataFrame] = []
    for info in financial_files(files):
        try:
            df = read_sheet(info.path, "Data HC", header=0)
        except Exception as exc:
            warnings.append(f"{info.file_name} / Data HC: failed to read sheet: {exc}")
            continue
        if df.empty:
            warnings.append(f"{info.file_name} / Data HC: sheet is empty; skipped.")
            continue
        first_t = next((col for col in df.columns if clean_text(col) and clean_text(col).startswith("T")), None)
        if first_t is None:
            warnings.append(f"{info.file_name} / Data HC: no column starting with T found; skipped.")
            continue
        df = df.rename(columns={first_t: "cost_center"})
        id_col = "cost_center"
        value_cols = [col for col in df.columns if col != id_col]
        df = df.melt(id_vars=[id_col], value_vars=value_cols, var_name="bu", value_name="mm")
        clean_dataframe_text(df, ["cost_center", "bu"])
        df["bu"] = df["bu"].replace({"BOD": "BOM", "HN": "DHN", "DN": "DDN"})
        df["mm"] = to_numeric(df["mm"])
        df = df[(df["bu"] != "Y2026") & (df["cost_center"] != "Total MM")]
        df["source_name"] = info.file_name
        df["report_year"] = info.report_year
        df["report_month"] = info.report_month
        report_date = month_report_date(info.report_year, info.report_month)
        df["report_date"] = report_date.date() if report_date is not None else None
        df["center_order"] = df["cost_center"].map(center_order)
        if not df.empty:
            frames.append(df[out_cols])
    return pd.concat(frames, ignore_index=True) if frames else empty_frame(out_cols)


def transform_dim_bu(latest: ExcelFileInfo | None, warnings: list[str]) -> pd.DataFrame:
    cols = ["bu", "center", "bu_order", "khoi", "center_for_pnl_cal", "bu_key"]
    if latest is None:
        warnings.append("No latest financial report found; dim_bu left empty.")
        return empty_frame(cols)
    try:
        raw = read_sheet(latest.path, "P&L by BU Detail.26", header=None)
    except Exception as exc:
        warnings.append(f"{latest.file_name} / P&L by BU Detail.26: failed to read sheet: {exc}")
        return empty_frame(cols)
    df = raw.iloc[2:4].transpose().dropna(how="all").iloc[4:, :2].copy()
    df.columns = ["bu", "center"]
    clean_dataframe_text(df, ["bu", "center"])
    df = df[df["bu"].notna() & df["center"].notna()].drop_duplicates(["bu", "center"]).reset_index(drop=True)
    df["bu_order"] = range(1, len(df) + 1)
    df["khoi"] = df.apply(lambda row: khoi_from_center(row["center"], row["bu"]), axis=1)
    df["center_for_pnl_cal"] = df["bu"].map(center_for_pnl_cal)
    df["bu_key"] = df["bu"].map(bu_key)
    return df[cols]


def transform_dim_center(dim_bu: pd.DataFrame) -> pd.DataFrame:
    if dim_bu.empty:
        return empty_frame(["khoi", "khoi_order"])
    df = dim_bu[["khoi"]].dropna().drop_duplicates().copy()
    df["khoi_order"] = df["khoi"].map(khoi_order)
    return df.sort_values("khoi_order").reset_index(drop=True)


def transform_data_plan(latest: ExcelFileInfo | None, warnings: list[str], mappings: list[dict[str, str]]) -> pd.DataFrame:
    out_cols = ["y_2026", "service", "company", "khoi", "department", "department_raw", "khoi_mapped", "exp_rev_bo_phan", "pnl_bo_phan_bod_review", "exp_rev_total", "exp_m_vnd", "rev_m_vnd", "pnl_y2025", "diff_vs_2024"]
    if latest is None:
        return empty_frame(out_cols)
    try:
        df = read_sheet(latest.path, "Data Plan", header=2)
    except Exception as exc:
        warnings.append(f"{latest.file_name} / Data Plan: failed to read sheet: {exc}")
        return empty_frame(out_cols)
    spec = {
        "y_2026": {"candidates": ["Y.2026"]},
        "service": {"candidates": ["Service"]},
        "company": {"candidates": ["Company"]},
        "khoi": {"candidates": ["Khối"]},
        "department": {"candidates": ["Department"]},
        "exp_rev_bo_phan": {"candidates": ["EXP/REV bộ phận"]},
        "pnl_bo_phan_bod_review": {"candidates": ["PnL bộ phận (BOD review)"]},
        "exp_rev_total": {"candidates": ["EXP/REV Total"]},
        "exp_m_vnd": {"candidates": ["EXP (m.VND)"]},
        "rev_m_vnd": {"candidates": ["REV (m.VND)"]},
        "pnl_y2025": {"candidates": ["PnL Y2025"]},
        "diff_vs_2024": {"candidates": ["Diff (vs 2024)"]},
    }
    selected = select_required_columns(df, spec, latest.file_name, "Data Plan", warnings, mappings)
    if selected is None:
        return empty_frame(out_cols)
    selected = selected.dropna(how="all").iloc[1:].copy()
    selected[["company", "khoi", "service"]] = selected[["company", "khoi", "service"]].ffill()
    clean_dataframe_text(selected, ["y_2026", "service", "company", "khoi", "department"])
    selected["department_raw"] = selected["department"]
    selected["department"] = selected["department"].map(split_department)
    selected = selected.explode("department", ignore_index=True)
    selected["khoi_mapped"] = selected["khoi"].map(data_plan_khoi)
    for col in ["exp_rev_bo_phan", "pnl_bo_phan_bod_review", "exp_rev_total", "exp_m_vnd", "rev_m_vnd", "pnl_y2025", "diff_vs_2024"]:
        selected[col] = to_numeric(selected[col])
    return selected[out_cols]


def transform_data_y25(latest: ExcelFileInfo | None, warnings: list[str], mappings: list[dict[str, str]]) -> pd.DataFrame:
    out_cols = ["metric", "y2025", "pnl_actual", "pnl_2024", "plan_y_2025", "pnl_plan_worst", "pct_exp", "pnl_plan_y25_base", "month_name", "value", "month_no", "year", "date"]
    if latest is None:
        return empty_frame(out_cols)
    try:
        df = read_sheet(latest.path, "Data Y25", header=2)
    except Exception as exc:
        warnings.append(f"{latest.file_name} / Data Y25: failed to read sheet: {exc}")
        return empty_frame(out_cols)
    spec = {
        "metric": {"candidates": ["SAVVYCOM"]},
        "y2025": {"candidates": ["Y2025"]},
        "pnl_actual": {"candidates": ["P&L Actutal"]},
        "pnl_2024": {"candidates": ["P&L 2024"]},
        "plan_y_2025": {"candidates": ["Plan Y.2025"]},
        "pnl_plan_worst": {"candidates": ["P&L Plan (worst)"]},
        "pct_exp": {"candidates": ["%/Exp"]},
        "pnl_plan_y25_base": {"candidates": ["Pnl Plan Y.25 (Base)"]},
        **{month: {"candidates": [month]} for month in MONTHS},
    }
    selected = select_required_columns(df, spec, latest.file_name, "Data Y25", warnings, mappings)
    if selected is None:
        return empty_frame(out_cols)
    selected = selected.dropna(how="all").copy()
    clean_dataframe_text(selected, ["metric"])
    numeric_base = ["y2025", "pnl_actual", "pnl_2024", "plan_y_2025", "pnl_plan_worst", "pct_exp", "pnl_plan_y25_base"]
    for col in numeric_base:
        selected[col] = to_numeric(selected[col])
    melted = selected.melt(id_vars=["metric", *numeric_base], value_vars=MONTHS, var_name="month_name", value_name="value")
    melted["value"] = to_numeric(melted["value"])
    melted["month_no"] = melted["month_name"].map(MONTH_NO)
    melted["year"] = 2025
    melted["date"] = pd.to_datetime(dict(year=melted["year"], month=melted["month_no"], day=1)).dt.date
    return melted[out_cols]


def transform_mapping_file(path: Path, table: str, warnings: list[str], mappings: list[dict[str, str]], pnlbbu: bool) -> pd.DataFrame:
    out_cols = ["level_1", "level_2", "level_3", "level_4", "level1_order", "level2_order", "level3_order", "level4_order", "join_key"]
    if not path.exists():
        warnings.append(f"{path.name}: mapping file not found; {table} left empty.")
        return empty_frame(out_cols)
    try:
        df = read_sheet(path, "Mapping", header=0)
    except Exception as exc:
        warnings.append(f"{path.name} / Mapping: failed to read sheet: {exc}")
        return empty_frame(out_cols)
    spec = {
        "level_1": {"candidates": ["Level 1"]},
        "level1_order": {"candidates": ["Level1_Order"]},
        "level_2": {"candidates": ["Level 2"]},
        "level2_order": {"candidates": ["Level2_Order"]},
        "level_3": {"candidates": ["Level 3"]},
        "level3_order": {"candidates": ["Level3_Order"]},
        "level_4": {"candidates": ["Level 4"]},
        "level4_order": {"candidates": ["Level4_Order"]},
    }
    selected = select_required_columns(df, spec, path.name, "Mapping", warnings, mappings)
    if selected is None:
        return empty_frame(out_cols)
    clean_dataframe_text(selected, list(selected.columns))
    selected = selected.replace({"": None})
    if not pnlbbu:
        selected["level_2"] = selected["level_2"].replace({"DDX": "DX"})
        selected["level_1"] = selected["level_1"].replace({"Expense": "Total Expense"})
    selected["join_key"] = selected.apply(
        lambda row: mapping_join_key(row["level_1"], row["level_2"], row["level_3"], row["level_4"], pnlbbu=pnlbbu),
        axis=1,
    )
    return selected[out_cols]


def transform_access_code(path: Path, warnings: list[str], mappings: list[dict[str, str]]) -> pd.DataFrame:
    out_cols = ["access_code", "is_admin", "is_active"]
    if not path.exists():
        warnings.append("AccessCode.xlsx not found; access_code left empty.")
        return empty_frame(out_cols)
    df = read_sheet(path, "AccessCode", header=0)
    spec = {
        "access_code": {"candidates": ["AccessCode"]},
        "is_admin": {"candidates": ["isAdmin", "IsAdmin"]},
        "is_active": {"candidates": ["isActive", "IsActive"]},
    }
    selected = select_required_columns(df, spec, path.name, "AccessCode", warnings, mappings)
    if selected is None:
        return empty_frame(out_cols)
    clean_dataframe_text(selected, ["access_code"])
    selected["is_admin"] = pd.to_numeric(selected["is_admin"], errors="coerce").fillna(0).astype(int)
    selected["is_active"] = pd.to_numeric(selected["is_active"], errors="coerce").fillna(0).astype(int)
    return selected[out_cols]


def transform_access_map(path: Path, warnings: list[str], mappings: list[dict[str, str]]) -> pd.DataFrame:
    out_cols = ["access_code", "bu", "page_scope", "is_active"]
    if not path.exists():
        warnings.append("AccessMap.xlsx not found; access_map left empty.")
        return empty_frame(out_cols)
    df = read_sheet(path, "AccessMap", header=0)
    spec = {
        "access_code": {"candidates": ["AccessCode"]},
        "bu": {"candidates": ["BU"]},
        "page_scope": {"candidates": ["PageScope"]},
        "is_active": {"candidates": ["isActive", "IsActive"]},
    }
    selected = select_required_columns(df, spec, path.name, "AccessMap", warnings, mappings)
    if selected is None:
        return empty_frame(out_cols)
    clean_dataframe_text(selected, ["access_code", "bu", "page_scope"])
    selected["is_active"] = pd.to_numeric(selected["is_active"], errors="coerce").fillna(0).astype(int)
    return selected[out_cols]


def transform_plan_summary(path: Path, warnings: list[str], mappings: list[dict[str, str]]) -> pd.DataFrame:
    out_cols = ["date", "year", "month_no", "plan_rev_month", "plan_rev_ytd", "plan_pnl_month", "plan_pnl_ytd"]
    if not path.exists():
        warnings.append("plan_data_2026.xlsx not found; data_plan_2026_summary left empty.")
        return empty_frame(out_cols)
    try:
        xls = pd.ExcelFile(path, engine="openpyxl")
        sheet = xls.sheet_names[0]
        df = pd.read_excel(xls, sheet_name=sheet, header=0)
    except Exception as exc:
        warnings.append(f"plan_data_2026.xlsx: failed to read workbook: {exc}")
        return empty_frame(out_cols)
    spec = {
        "year": {"candidates": ["Year"]},
        "month_no": {"candidates": ["Month"]},
        "plan_rev_month": {"candidates": ["Plan REV month"]},
        "plan_rev_ytd": {"candidates": ["Plan REV YTD"]},
        "plan_pnl_month": {"candidates": ["Plan PnL month"]},
        "plan_pnl_ytd": {"candidates": ["Plan PnL YTD"]},
    }
    selected = select_required_columns(df, spec, path.name, sheet, warnings, mappings)
    if selected is None:
        warnings.append("plan_data_2026.xlsx: layout could not be confirmed; data_plan_2026_summary left empty.")
        return empty_frame(out_cols)
    for col in ["year", "month_no"]:
        selected[col] = pd.to_numeric(selected[col], errors="coerce").astype("Int64")
    for col in ["plan_rev_month", "plan_rev_ytd", "plan_pnl_month", "plan_pnl_ytd"]:
        selected[col] = to_numeric(selected[col])
    selected = selected.dropna(subset=["year", "month_no"]).copy()
    selected["date"] = pd.to_datetime(dict(year=selected["year"].astype(int), month=selected["month_no"].astype(int), day=1)).dt.date
    selected["year"] = selected["year"].astype(int)
    selected["month_no"] = selected["month_no"].astype(int)
    return selected[out_cols]


def build_frbi_finance(fact_revenue: pd.DataFrame, fact_expense: pd.DataFrame, fact_headcount: pd.DataFrame, latest: ExcelFileInfo | None) -> pd.DataFrame:
    cols = ["bu", "revenue", "phat_sinh_no", "phat_sinh_co", "mm", "report_date", "join_key"]
    parts: list[pd.DataFrame] = []
    if not fact_revenue.empty:
        rev = fact_revenue.copy()
        rev["revenue_block"] = rev["bu"].map(revenue_block_finance)
        rev = rev[rev["revenue_block"].isin(["Dev", "JSV"]) & (rev["bu"] != "DRM")]
        rev["join_key"] = "REV_" + rev["bu"].astype(str)
        rev["phat_sinh_no"] = None
        rev["phat_sinh_co"] = None
        rev["mm"] = None
        parts.append(rev[cols])
    if not fact_expense.empty:
        exp = fact_expense.copy()
        exp["temp"] = exp["cost_center"].map(
            lambda value: "Expense"
            if clean_text(value) in {"Delivery", "Sale", "Support"}
            else clean_text(value)
            if clean_text(value) in {"Over head detail", "Financial expense"}
            else None
        )
        exp = exp[exp["temp"].notna()].copy()
        exp["join_key"] = "EXP_" + exp["temp"].astype(str) + "_" + exp["cost_items"].astype(str)
        exp["revenue"] = None
        exp["mm"] = None
        parts.append(exp[cols])
    if not fact_headcount.empty:
        hc = fact_headcount.copy()
        hc["join_key"] = "HC_" + hc["cost_center"].astype(str)
        hc["revenue"] = None
        hc["phat_sinh_no"] = None
        hc["phat_sinh_co"] = None
        parts.append(hc[cols])
    parts = [part for part in parts if not part.empty]
    return pd.concat(parts, ignore_index=True) if parts else empty_frame(cols)


def build_pnlbbu_finance(fact_revenue: pd.DataFrame, fact_expense: pd.DataFrame, fact_headcount: pd.DataFrame) -> pd.DataFrame:
    cols = ["bu", "revenue", "phat_sinh_no", "phat_sinh_co", "mm", "report_date", "join_key"]
    parts: list[pd.DataFrame] = []
    if not fact_revenue.empty:
        rev = fact_revenue.copy()
        rev["revenue_block"] = rev["bu"].map(revenue_block_finance)
        rev = rev[(rev["revenue_block"] != "Sales") & (rev["bu"] != "DRM")].copy()
        rev["customer"] = rev["revenue_block"].map(lambda value: "JSV" if value == "JSV" else "Customer")
        rev["join_key"] = "REV_" + rev["customer"].astype(str)
        rev["phat_sinh_no"] = None
        rev["phat_sinh_co"] = None
        rev["mm"] = None
        parts.append(rev[cols])
    if not fact_expense.empty:
        exp = fact_expense.copy()
        exp["join_key"] = "EXP_" + exp["cost_center"].astype(str) + "_" + exp["cost_items"].astype(str)
        exp["revenue"] = None
        exp["mm"] = None
        parts.append(exp[cols])
    if not fact_headcount.empty:
        hc = fact_headcount.copy()
        hc["join_key"] = "HC_" + hc["cost_center"].astype(str)
        hc["revenue"] = None
        hc["phat_sinh_no"] = None
        hc["phat_sinh_co"] = None
        parts.append(hc[cols])
    parts = [part for part in parts if not part.empty]
    return pd.concat(parts, ignore_index=True) if parts else empty_frame(cols)


def unmatched_values(left: pd.Series, right: pd.Series) -> list[str]:
    left_values = {clean_text(value) for value in left.dropna().unique()}
    right_values = {clean_text(value) for value in right.dropna().unique()}
    return sorted(value for value in left_values - right_values if value)


def old_pnlbbu_headcount_join_key(row: pd.Series) -> str | None:
    level_2 = clean_text(row.get("level_2"))
    level_3 = clean_text(row.get("level_3"))
    hc_part = level_2 or level_3
    return f"HC_{hc_part}" if hc_part else None


def build_summary(tables: dict[str, pd.DataFrame], files: list[ExcelFileInfo], latest: ExcelFileInfo | None, warnings: list[str], mappings: list[dict[str, str]], dry_run: bool) -> dict[str, Any]:
    row_counts = {table: int(len(df)) for table, df in tables.items()}
    fact_revenue = tables["pbi_stg.fact_revenue"]
    fact_expense = tables["pbi_stg.fact_expense"]
    fact_headcount = tables["pbi_stg.fact_headcount"]
    frbi = tables["pbi_stg.frbi_finance"]
    pnlbbu = tables["pbi_stg.pnlbbu_finance"]
    dim_bu = tables["pbi_stg.dim_bu"]
    dim_frbi = tables["pbi_stg.dim_frbi_mapping"]
    dim_pnl = tables["pbi_stg.dim_pnlbbu_mapping"]
    unmatched_frbi = unmatched_values(frbi["join_key"], dim_frbi["join_key"]) if not frbi.empty and not dim_frbi.empty else []
    unmatched_pnl = unmatched_values(pnlbbu["join_key"], dim_pnl["join_key"]) if not pnlbbu.empty and not dim_pnl.empty else []
    pnlbbu_hc_finance_keys = sorted(
        clean_text(value)
        for value in pnlbbu.loc[pnlbbu["join_key"].astype(str).str.startswith("HC_"), "join_key"].dropna().unique()
        if clean_text(value)
    ) if not pnlbbu.empty else []
    headcount_mapping = dim_pnl[dim_pnl["level_1"].eq("Headcount")].copy() if not dim_pnl.empty else pd.DataFrame()
    headcount_mapping_rows: list[dict[str, Any]] = []
    old_dim_pnl_keys = dim_pnl["join_key"].copy() if not dim_pnl.empty else pd.Series(dtype=object)
    if not headcount_mapping.empty:
        for index, row in headcount_mapping.iterrows():
            old_key = old_pnlbbu_headcount_join_key(row)
            old_dim_pnl_keys.loc[index] = old_key
            headcount_mapping_rows.append(
                {
                    "level_1": clean_text(row.get("level_1")),
                    "level_2": clean_text(row.get("level_2")),
                    "level_3": clean_text(row.get("level_3")),
                    "level_4": clean_text(row.get("level_4")),
                    "old_join_key": old_key,
                    "join_key": clean_text(row.get("join_key")),
                }
            )
    unmatched_pnl_before = (
        unmatched_values(pnlbbu["join_key"], old_dim_pnl_keys)
        if not pnlbbu.empty and not old_dim_pnl_keys.empty
        else []
    )
    bu_fact_values = pd.concat(
        [df["bu"] for df in [fact_revenue, fact_expense, fact_headcount] if not df.empty],
        ignore_index=True,
    ) if any(not df.empty for df in [fact_revenue, fact_expense, fact_headcount]) else pd.Series(dtype=object)
    unmatched_bu = unmatched_values(bu_fact_values.map(bu_key), dim_bu["bu_key"]) if not dim_bu.empty else []
    return {
        "dry_run": dry_run,
        "file_manifest_summary": {
            "excel_file_count": len(files),
            "financial_report_count": len(financial_files(files)),
        },
        "latest_financial_report": None
        if latest is None
        else {
            "file_name": latest.file_name,
            "report_year": latest.report_year,
            "report_month": latest.report_month,
            "version_text": latest.version_text,
        },
        "row_counts": row_counts,
        "totals": {
            "revenue": float(pd.to_numeric(fact_revenue.get("revenue", pd.Series(dtype=float)), errors="coerce").fillna(0).sum()),
            "phat_sinh_no": float(pd.to_numeric(fact_expense.get("phat_sinh_no", pd.Series(dtype=float)), errors="coerce").fillna(0).sum()),
            "phat_sinh_co": float(pd.to_numeric(fact_expense.get("phat_sinh_co", pd.Series(dtype=float)), errors="coerce").fillna(0).sum()),
            "mm": float(pd.to_numeric(fact_headcount.get("mm", pd.Series(dtype=float)), errors="coerce").fillna(0).sum()),
        },
        "warnings": warnings,
        "warning_count": len(warnings),
        "actual_column_mappings": mappings,
        "unmatched_join_keys": {
            "frbi_finance": unmatched_frbi,
            "pnlbbu_finance": unmatched_pnl,
            "frbi_finance_count": len(unmatched_frbi),
            "pnlbbu_finance_count": len(unmatched_pnl),
            "pnlbbu_finance_before_headcount_fix": unmatched_pnl_before,
            "pnlbbu_finance_before_headcount_fix_count": len(unmatched_pnl_before),
        },
        "unmatched_bu": {"values": unmatched_bu, "count": len(unmatched_bu)},
        "join_key_debug": {
            "pnlbbu_headcount_old_logic": "HC_ + first non-empty of Level 2, Level 3",
            "pnlbbu_headcount_new_logic": "HC_ + deepest populated mapping level: Level 4, else Level 3, else Level 2",
            "pnlbbu_finance_hc_join_keys": pnlbbu_hc_finance_keys,
            "pnlbbu_headcount_mapping_rows": headcount_mapping_rows,
        },
    }


def write_reports(summary: dict[str, Any], output_dir: Path) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "load_summary.json"
    md_path = output_dir / "load_summary.md"
    json_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# Load Summary",
        "",
        f"- Dry run: {summary['dry_run']}",
        f"- Excel files: {summary['file_manifest_summary']['excel_file_count']}",
        f"- Financial reports: {summary['file_manifest_summary']['financial_report_count']}",
        f"- Latest financial report: `{(summary['latest_financial_report'] or {}).get('file_name', 'not found')}`",
        f"- Warning count: {summary['warning_count']}",
        f"- FRBI unmatched join_key count: {summary['unmatched_join_keys']['frbi_finance_count']}",
        f"- PnLBBU unmatched join_key count before Headcount fix: {summary['unmatched_join_keys']['pnlbbu_finance_before_headcount_fix_count']}",
        f"- PnLBBU unmatched join_key count: {summary['unmatched_join_keys']['pnlbbu_finance_count']}",
        f"- Unmatched BU count: {summary['unmatched_bu']['count']}",
        "",
        "## Row Counts",
        "",
    ]
    for table, count in summary["row_counts"].items():
        lines.append(f"- `{table}`: {count}")
    lines.extend(["", "## Totals", ""])
    for key, value in summary["totals"].items():
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Data Exp Column Mappings", ""])
    for item in summary["actual_column_mappings"]:
        if item["sheet_name"] == "Data exp":
            lines.append(f"- `{item['file_name']}`: `{item['target_column']}` <- `{item['actual_column']}`")
    lines.extend(["", "## Warnings", ""])
    if summary["warnings"]:
        for warning in summary["warnings"]:
            lines.append(f"- {warning}")
    else:
        lines.append("- None")
    lines.extend(["", "## Unmatched Join Keys", ""])
    lines.append(f"- PnLBBU before Headcount fix: {', '.join(summary['unmatched_join_keys']['pnlbbu_finance_before_headcount_fix'][:50]) or 'None'}")
    lines.append(f"- FRBI: {', '.join(summary['unmatched_join_keys']['frbi_finance'][:50]) or 'None'}")
    lines.append(f"- PnLBBU: {', '.join(summary['unmatched_join_keys']['pnlbbu_finance'][:50]) or 'None'}")
    lines.extend(["", "## PnLBBU Headcount Join Key Debug", ""])
    lines.append(f"- Old logic: {summary['join_key_debug']['pnlbbu_headcount_old_logic']}")
    lines.append(f"- New logic: {summary['join_key_debug']['pnlbbu_headcount_new_logic']}")
    lines.append(f"- Finance HC keys: {', '.join(summary['join_key_debug']['pnlbbu_finance_hc_join_keys']) or 'None'}")
    lines.append("")
    lines.append("| Level 1 | Level 2 | Level 3 | Level 4 | Old join_key | New join_key |")
    lines.append("| --- | --- | --- | --- | --- | --- |")
    for row in summary["join_key_debug"]["pnlbbu_headcount_mapping_rows"]:
        lines.append(
            "| "
            + " | ".join(
                [
                    row.get("level_1") or "",
                    row.get("level_2") or "",
                    row.get("level_3") or "",
                    row.get("level_4") or "",
                    row.get("old_join_key") or "",
                    row.get("join_key") or "",
                ]
            )
            + " |"
        )
    lines.extend(["", "## Unmatched BU", ""])
    lines.append(", ".join(summary["unmatched_bu"]["values"][:50]) or "None")
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return json_path, md_path


def transform_all(input_dir: Path, dry_run: bool) -> tuple[dict[str, pd.DataFrame], dict[str, Any]]:
    warnings: list[str] = []
    mappings: list[dict[str, str]] = []
    files = discover_excel_files(input_dir)
    latest = latest_financial(files)
    tables: dict[str, pd.DataFrame] = {}
    tables["pbi_raw.file_manifest"] = manifest_dataframe(files)
    fact_revenue, raw_revenue = transform_revenue(latest, warnings)
    tables["pbi_stg.fact_revenue"] = fact_revenue
    tables["pbi_stg.raw_data_revenue"] = raw_revenue
    fact_expense = transform_expense(files, warnings, mappings)
    fact_headcount = transform_headcount(files, warnings)
    tables["pbi_stg.fact_expense"] = fact_expense
    tables["pbi_stg.fact_headcount"] = fact_headcount
    dim_bu = transform_dim_bu(latest, warnings)
    tables["pbi_stg.dim_bu"] = dim_bu
    tables["pbi_stg.dim_center"] = transform_dim_center(dim_bu)
    tables["pbi_stg.data_plan"] = transform_data_plan(latest, warnings, mappings)
    tables["pbi_stg.data_y25"] = transform_data_y25(latest, warnings, mappings)
    tables["pbi_stg.data_plan_2026_summary"] = transform_plan_summary(input_dir / "plan_data_2026.xlsx", warnings, mappings)
    tables["pbi_stg.dim_frbi_mapping"] = transform_mapping_file(input_dir / "FR_Mapping_Ordered.xlsx", "dim_frbi_mapping", warnings, mappings, pnlbbu=False)
    tables["pbi_stg.dim_pnlbbu_mapping"] = transform_mapping_file(input_dir / "pnl_by_bu_mapping_ordered.xlsx", "dim_pnlbbu_mapping", warnings, mappings, pnlbbu=True)
    tables["pbi_stg.access_code"] = transform_access_code(input_dir / "AccessCode.xlsx", warnings, mappings)
    tables["pbi_stg.access_map"] = transform_access_map(input_dir / "AccessMap.xlsx", warnings, mappings)
    tables["pbi_stg.frbi_finance"] = build_frbi_finance(fact_revenue, fact_expense, fact_headcount, latest)
    tables["pbi_stg.pnlbbu_finance"] = build_pnlbbu_finance(fact_revenue, fact_expense, fact_headcount)
    ordered = {name: tables[name] for name in TABLE_ORDER}
    return ordered, build_summary(ordered, files, latest, warnings, mappings, dry_run)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Transform Power BI Excel files and load PostgreSQL staging tables.")
    parser.add_argument("--input-dir", default="Data")
    parser.add_argument("--output-dir", default="reports")
    parser.add_argument("--mode", default="full-refresh", choices=["full-refresh"])
    parser.add_argument("--dry-run", action="store_true", help="Transform and write reports without loading PostgreSQL.")
    parser.add_argument("--apply-ddl", action="store_true", help="Apply db/migrations/001-004 before loading.")
    return parser.parse_args()


def main() -> int:
    py_warnings.filterwarnings("ignore", category=FutureWarning)
    args = parse_args()
    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    if not input_dir.exists():
        print(f"Input directory not found: {input_dir}", file=sys.stderr)
        return 1
    tables, summary = transform_all(input_dir, dry_run=args.dry_run)
    if not args.dry_run:
        engine = db_utils.create_engine_from_env()
        if args.apply_ddl:
            migration_paths = sorted(Path("db/migrations").glob("00[1-4]_*.sql"))
            db_utils.apply_migrations(engine, migration_paths)
        db_utils.truncate_for_full_refresh(engine)
        for table in TABLE_ORDER:
            db_utils.load_dataframe(engine, table, tables[table])
        summary["db_validation"] = db_utils.validation_counts(engine)
    json_path, md_path = write_reports(summary, output_dir)

    latest = summary["latest_financial_report"]["file_name"] if summary["latest_financial_report"] else "not found"
    print(f"Latest financial report: {latest}")
    print("Tables loaded" + (" (dry-run only)" if args.dry_run else "") + ":")
    for table, count in summary["row_counts"].items():
        print(f"  {table}: {count}")
    unmatched = summary["unmatched_join_keys"]["frbi_finance_count"] + summary["unmatched_join_keys"]["pnlbbu_finance_count"]
    print(f"Warnings: {summary['warning_count']}")
    print(f"Unmatched join keys: {unmatched}")
    print(f"JSON report: {json_path}")
    print(f"Markdown report: {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
