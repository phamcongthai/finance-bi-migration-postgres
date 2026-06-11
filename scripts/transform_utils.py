#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Excel transform helpers for loading Power BI staging tables."""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd


FINANCIAL_RE = re.compile(
    r"^Financial report YTD (?P<year>\d{4})\.(?P<month>\d{1,2}) (?P<version>v[^.]+(?:\.[^.]+)*)\.xlsx$",
    re.IGNORECASE,
)

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTH_NO = {name: idx for idx, name in enumerate(MONTHS, start=1)}
REV_BU = ["ANU", "BFSI", "DDN", "DDX", "DHN", "IML", "JPN", "JSV", "SHK", "TPC", "VNX", "DRM"]


@dataclass(frozen=True)
class ExcelFileInfo:
    path: Path
    file_name: str
    file_type: str
    report_year: int | None
    report_month: int | None
    version_text: str | None
    snapshot_key: int | None
    file_size: int
    file_hash: str
    is_latest_financial_report: bool = False


def normalize_space(value: Any) -> str:
    if value is None or pd.isna(value):
        return ""
    text = str(value).replace("\r", " ").replace("\n", " ").replace("\xa0", " ")
    return re.sub(r"\s+", " ", text).strip()


def normalize_key(value: Any) -> str:
    text = normalize_space(value).lower()
    text = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in text if not unicodedata.combining(ch))


def clean_text(value: Any) -> str | None:
    text = normalize_space(value)
    return text or None


def bu_key(value: Any) -> str | None:
    text = clean_text(value)
    return text.upper() if text else None


def to_numeric(series: pd.Series) -> pd.Series:
    return pd.to_numeric(series, errors="coerce").fillna(0)


def parse_financial_file(path: Path) -> dict[str, Any]:
    match = FINANCIAL_RE.match(path.name)
    if not match:
        return {
            "file_type": "unknown",
            "report_year": None,
            "report_month": None,
            "version_text": None,
            "snapshot_key": None,
        }
    year = int(match.group("year"))
    month = int(match.group("month"))
    return {
        "file_type": "financial_report_ytd",
        "report_year": year,
        "report_month": month,
        "version_text": match.group("version"),
        "snapshot_key": year * 100 + month,
    }


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def discover_excel_files(input_dir: Path) -> list[ExcelFileInfo]:
    files: list[ExcelFileInfo] = []
    for path in sorted(input_dir.rglob("*.xlsx"), key=lambda item: str(item).lower()):
        if path.name.startswith("~$"):
            continue
        parsed = parse_financial_file(path)
        files.append(
            ExcelFileInfo(
                path=path,
                file_name=path.name,
                file_type=parsed["file_type"],
                report_year=parsed["report_year"],
                report_month=parsed["report_month"],
                version_text=parsed["version_text"],
                snapshot_key=parsed["snapshot_key"],
                file_size=path.stat().st_size,
                file_hash=sha256_file(path),
            )
        )

    latest_key = max(
        (item.snapshot_key for item in files if item.file_type == "financial_report_ytd" and item.snapshot_key),
        default=None,
    )
    return [
        ExcelFileInfo(
            path=item.path,
            file_name=item.file_name,
            file_type=item.file_type,
            report_year=item.report_year,
            report_month=item.report_month,
            version_text=item.version_text,
            snapshot_key=item.snapshot_key,
            file_size=item.file_size,
            file_hash=item.file_hash,
            is_latest_financial_report=bool(latest_key and item.snapshot_key == latest_key),
        )
        for item in files
    ]


def manifest_dataframe(files: list[ExcelFileInfo]) -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "file_name": item.file_name,
                "file_path": str(item.path),
                "file_type": item.file_type,
                "report_year": item.report_year,
                "report_month": item.report_month,
                "version_text": item.version_text,
                "file_size": item.file_size,
                "file_hash": item.file_hash,
                "is_latest_financial_report": item.is_latest_financial_report,
            }
            for item in files
        ]
    )


def read_sheet(path: Path, sheet_name: str, header: int = 0, **kwargs: Any) -> pd.DataFrame:
    return pd.read_excel(path, sheet_name=sheet_name, header=header, engine="openpyxl", **kwargs)


def header_columns(path: Path, sheet_name: str, header: int) -> list[str]:
    df = read_sheet(path, sheet_name, header=header, nrows=0)
    return list(df.columns)


def resolve_column(
    columns: list[str],
    candidates: list[str],
    contains_any: list[str] | None = None,
    prefer_last: bool = False,
) -> str | None:
    by_exact = {str(col): col for col in columns}
    for candidate in candidates:
        if candidate in by_exact:
            return by_exact[candidate]

    normalized_candidates = {normalize_key(candidate) for candidate in candidates}
    matches = [col for col in columns if normalize_key(col) in normalized_candidates]
    if matches:
        return matches[-1] if prefer_last else matches[0]

    contains_any = contains_any or []
    matches = []
    for col in columns:
        normalized = normalize_key(col)
        if any(token in normalized for token in contains_any):
            matches.append(col)
    if matches:
        return matches[-1] if prefer_last else matches[0]
    return None


def select_required_columns(
    df: pd.DataFrame,
    spec: dict[str, dict[str, Any]],
    file_name: str,
    sheet_name: str,
    warnings: list[str],
    mappings: list[dict[str, str]],
) -> pd.DataFrame | None:
    columns = list(df.columns)
    selected: dict[str, str] = {}
    for target, rule in spec.items():
        actual = resolve_column(
            columns,
            rule.get("candidates", []),
            rule.get("contains_any"),
            rule.get("prefer_last", False),
        )
        if actual is None:
            warnings.append(f"{file_name} / {sheet_name}: missing required column for {target}.")
            return None
        selected[target] = actual
        mappings.append(
            {
                "file_name": file_name,
                "sheet_name": sheet_name,
                "target_column": target,
                "actual_column": str(actual),
            }
        )
    return df[list(selected.values())].rename(columns={actual: target for target, actual in selected.items()})


def clean_dataframe_text(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    for column in columns:
        if column in df.columns:
            df[column] = df[column].map(clean_text)
    return df


def month_report_date(year: int | None, month_no: int | None) -> pd.Timestamp | None:
    if not year or not month_no:
        return None
    return pd.Timestamp(year=int(year), month=int(month_no), day=1)


def revenue_block_main(bu: Any) -> str:
    value = clean_text(bu) or ""
    if value in {"DHN", "DDN", "DX", "BFSI"}:
        return "Dev"
    if value == "JSV":
        return "JSV"
    return "Sales"


def revenue_block_finance(bu: Any) -> str:
    value = clean_text(bu) or ""
    if value.startswith("D") or value == "BFSI":
        return "Dev"
    if value == "JSV":
        return "JSV"
    return "Sales"


def center_for_pnl_cal(bu: Any) -> str | None:
    value = clean_text(bu)
    if value in {"DHN", "DDN", "DX", "BFSI", "Internal", "DRM", "PQA", "DEV"}:
        return "Delivery"
    if value in {"MKT", "REV", "TPC", "SHK", "ANU", "VNX", "IML", "JPN", "SBC"}:
        return "Sale"
    if value in {"BOM", "ACC", "ADM", "HRM", "TA", "IOD", "SAV"}:
        return "Support"
    if value == "JSV":
        return "JSV"
    return None


def khoi_from_center(center: Any, bu: Any) -> str | None:
    center_text = clean_text(center)
    bu_text = clean_text(bu)
    if center_text in {"Delivery", "Sale", "Support"}:
        return center_text
    if center_text == "Other" and bu_text == "JSV":
        return "JSV"
    return None


def center_order(value: Any) -> int:
    mapping = {"Delivery": 1, "Sale": 2, "Support": 3}
    return mapping.get(clean_text(value) or "", 4)


def khoi_order(value: Any) -> int:
    mapping = {"Delivery": 1, "Sale": 2, "Support": 3, "JSV": 4}
    return mapping.get(clean_text(value) or "", 5)


def data_plan_khoi(value: Any) -> str | None:
    mapping = {"DEV": "Delivery", "SAL": "Sale", "SUP": "Support", "JSV": "JSV"}
    return mapping.get(clean_text(value) or "")


def split_department(value: Any) -> list[str | None]:
    text = clean_text(value)
    if not text:
        return [None]
    composite = {
        "ADM,HRM,EA": ["ADM", "HRM", "EA"],
        "TA,OD,IC": ["TA", "OD", "IC"],
        "ACC,LEGAL": ["ACC", "Legal"],
    }
    upper = text.upper()
    if upper in composite:
        return composite[upper]
    final = {
        "DEV HN": "DHN",
        "DEV DN": "DDN",
        "BFSI (NEW DOMAIN)": "BFSI",
        "BFIS (NEW DOMAIN)": "BFSI",
        "PQA (DEV CHUNG)": "PQA",
        "SKR": "SKOR",
    }
    return [final.get(upper, text)]


def mapping_join_key(level_1: Any, level_2: Any, level_3: Any, level_4: Any, pnlbbu: bool) -> str | None:
    l1 = clean_text(level_1)
    l2 = clean_text(level_2)
    l3 = clean_text(level_3)
    l4 = clean_text(level_4)
    if not l1:
        return None
    if l1 == "Margin":
        return "MAR"
    if l1 == "Net Profit before tax":
        return "NPBT"
    if l1 == "Revenue" and l2:
        return f"REV_{l2}"
    if l1 in {"Expense", "Total Expense"} and l2 and (l4 or l3):
        return f"EXP_{l2}_{l4 or l3}"
    if l1 == "Headcount":
        hc_part = (l4 or l3 or l2) if pnlbbu else l3
        return f"HC_{hc_part}" if hc_part else None
    return None
