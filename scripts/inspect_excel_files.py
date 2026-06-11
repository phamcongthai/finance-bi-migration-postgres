#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Inspect Excel files in Data/ and write inventory reports.

This script is intentionally read-only for the input directory. It does not
transform data, load PostgreSQL, or create database tables.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable

try:
    from openpyxl import load_workbook
except ImportError as exc:  # pragma: no cover - exercised only without deps
    print(
        "Missing dependency: openpyxl. Install dependencies with: "
        "pip install -r requirements.txt",
        file=sys.stderr,
    )
    raise SystemExit(2) from exc


FINANCIAL_RE = re.compile(
    r"^Financial report YTD (?P<year>\d{4})\.(?P<month>\d{1,2}) (?P<version>v[^.]+(?:\.[^.]+)*)\.xlsx$",
    re.IGNORECASE,
)

MONTH_COLUMNS = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]

EXPECTED_FINANCIAL_SHEETS = [
    "Data Rev",
    "Data exp",
    "Data Plan",
    "Data Y25",
    "Data HC",
    "P&L by BU Detail.26",
]

EXPECTED_COLUMNS = {
    "Data Rev": ["Items", "Unit", *MONTH_COLUMNS],
    "Data exp": [
        "Ngày hạch toán",
        "Diễn giải (SVC)",
        "Phát sinh Nợ_1",
        "Phát sinh Có_2",
        "BU",
        "Cost center",
        "Cost items",
    ],
    "Data Plan": [
        "Y.2026",
        "Service",
        "Company",
        "Khối",
        "Department",
        "EXP/REV bộ phận",
        "PnL bộ phận (BOD review)",
        "EXP/REV Total",
        "EXP (m.VND)",
        "REV (m.VND)",
        "PnL Y2025",
        "Diff (vs 2024)",
    ],
    "Data Y25": [
        "SAVVYCOM",
        "Y2025",
        "P&L Actutal",
        "P&L 2024",
        "Plan Y.2025",
        "P&L Plan (worst)",
        "%/Exp",
        "Pnl Plan Y.25 (Base)",
        *MONTH_COLUMNS,
    ],
    "Mapping": [
        "Level 1",
        "Level1_Order",
        "Level 2",
        "Level2_Order",
        "Level 3",
        "Level3_Order",
        "Level 4",
        "Level4_Order",
    ],
    "AccessCode": ["AccessCode", "isAdmin", "isActive"],
    "AccessMap": ["AccessCode", "BU", "PageScope", "IsActive"],
}

EXPECTED_FILE_SHEETS = {
    "pnl_by_bu_mapping_ordered.xlsx": ["Mapping"],
    "fr_mapping_ordered.xlsx": ["Mapping"],
    "accesscode.xlsx": ["AccessCode"],
    "accessmap.xlsx": ["AccessMap"],
}


def normalize_column_name(value: Any) -> str:
    """Normalize Excel column names for soft validation."""
    if value is None:
        return ""
    text = str(value)
    text = text.replace("\r", " ").replace("\n", " ").replace("\xa0", " ")
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


def safe_cell_text(value: Any, max_len: int = 120) -> str:
    if value is None:
        return ""
    if isinstance(value, (dt.datetime, dt.date, dt.time)):
        text = value.isoformat()
    else:
        text = str(value)
    text = text.replace("\r", " ").replace("\n", " ").replace("\xa0", " ")
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) > max_len:
        return text[: max_len - 3] + "..."
    return text


def parse_financial_report_name(path: Path) -> dict[str, Any]:
    match = FINANCIAL_RE.match(path.name)
    if not match:
        return {
            "file_type": "unknown",
            "report_year": None,
            "report_month": None,
            "version_text": None,
            "snapshot_key": None,
            "pattern_matched": False,
        }
    year = int(match.group("year"))
    month = int(match.group("month"))
    return {
        "file_type": "financial_report_ytd",
        "report_year": year,
        "report_month": month,
        "version_text": match.group("version"),
        "snapshot_key": year * 100 + month,
        "pattern_matched": True,
    }


def row_values(sheet: Any, row_index: int) -> list[Any]:
    if row_index < 1 or sheet.max_row < row_index:
        return []
    return [cell.value for cell in sheet[row_index]]


def header_row_for(sheet_name: str, file_name: str, file_type: str) -> int:
    lower_name = file_name.lower()
    if file_type == "financial_report_ytd" and sheet_name in {
        "Data Rev",
        "Data exp",
        "Data Plan",
        "Data Y25",
    }:
        return 3
    if sheet_name in {"Data HC", "Mapping", "AccessCode", "AccessMap"}:
        return 1
    if lower_name == "plan_data_2026.xlsx":
        return 1
    return 1


def sheet_expected_columns(sheet_name: str) -> list[str]:
    return EXPECTED_COLUMNS.get(sheet_name, [])


def column_report(raw_columns: Iterable[Any]) -> list[dict[str, str]]:
    return [
        {"original": safe_cell_text(value), "normalized": normalize_column_name(value)}
        for value in raw_columns
        if safe_cell_text(value) or normalize_column_name(value)
    ]


def validate_expected_columns(
    file_name: str,
    sheet_name: str,
    columns: list[dict[str, str]],
) -> list[str]:
    expected = sheet_expected_columns(sheet_name)
    if not expected:
        return []
    normalized_columns = {item["normalized"] for item in columns}
    missing = [
        expected_name
        for expected_name in expected
        if normalize_column_name(expected_name) not in normalized_columns
    ]
    if not missing:
        return []
    return [
        f"{file_name} / {sheet_name}: missing expected columns after soft normalization: "
        + ", ".join(missing)
    ]


def validate_data_hc(
    file_name: str,
    sheet_name: str,
    columns: list[dict[str, str]],
) -> tuple[list[str], str | None]:
    if sheet_name != "Data HC":
        return [], None

    warnings: list[str] = []
    cost_center_column: str | None = None
    for item in columns:
        original = item["original"].strip()
        normalized = item["normalized"]
        if original.startswith("T") or normalized.startswith("t"):
            cost_center_column = item["original"]
            break

    if not cost_center_column:
        warnings.append(
            f"{file_name} / Data HC: no column starting with T found for Cost center detection."
        )

    if len(columns) < 2:
        warnings.append(
            f"{file_name} / Data HC: not enough BU/headcount columns available for unpivot inspection."
        )
    return warnings, cost_center_column


def validate_pl_detail_shape(file_name: str, sheet_name: str, rows: int, columns: int) -> list[str]:
    if sheet_name != "P&L by BU Detail.26":
        return []
    warnings: list[str] = []
    if rows < 4:
        warnings.append(
            f"{file_name} / {sheet_name}: fewer than 4 rows; Dim_BU logic needs rows 3-4 after skip 2."
        )
    if columns < 5:
        warnings.append(
            f"{file_name} / {sheet_name}: fewer than 5 columns; Dim_BU logic transposes then skips 4 rows."
        )
    return warnings


def expected_sheets_for_file(file_name: str, file_type: str) -> list[str]:
    if file_type == "financial_report_ytd":
        return EXPECTED_FINANCIAL_SHEETS
    return EXPECTED_FILE_SHEETS.get(file_name.lower(), [])


def preview_rows(sheet: Any, max_rows: int = 10, max_cols: int = 20) -> list[list[str]]:
    rows: list[list[str]] = []
    for row in sheet.iter_rows(max_row=max_rows, max_col=max_cols, values_only=True):
        rows.append([safe_cell_text(value) for value in row])
    return rows


def inspect_workbook(path: Path) -> tuple[dict[str, Any], list[str]]:
    parsed = parse_financial_report_name(path)
    file_warnings: list[str] = []
    file_report: dict[str, Any] = {
        "file_name": path.name,
        "relative_path": str(path),
        "extension": path.suffix,
        "file_size": path.stat().st_size,
        **parsed,
        "sheets": [],
        "warnings": [],
    }

    try:
        workbook = load_workbook(path, read_only=True, data_only=True)
    except Exception as exc:  # noqa: BLE001 - report and continue
        warning = f"{path.name}: failed to open workbook: {exc}"
        file_report["warnings"].append(warning)
        return file_report, [warning]

    sheet_names = workbook.sheetnames
    file_report["sheet_names"] = sheet_names

    for expected_sheet in expected_sheets_for_file(path.name, parsed["file_type"]):
        if expected_sheet not in sheet_names:
            file_warnings.append(f"{path.name}: missing expected sheet '{expected_sheet}'.")

    if path.name.lower() == "plan_data_2026.xlsx":
        file_warnings.append(
            "plan_data_2026.xlsx: confirm expected plan sheet name(s); report includes discovered sheets only."
        )

    for sheet_name in sheet_names:
        sheet = workbook[sheet_name]
        header_row = header_row_for(sheet_name, path.name, parsed["file_type"])
        raw_header = row_values(sheet, header_row)
        columns = column_report(raw_header)
        sheet_warnings = validate_expected_columns(path.name, sheet_name, columns)
        hc_warnings, cost_center_column = validate_data_hc(path.name, sheet_name, columns)
        sheet_warnings.extend(hc_warnings)
        sheet_warnings.extend(
            validate_pl_detail_shape(path.name, sheet_name, sheet.max_row, sheet.max_column)
        )
        file_warnings.extend(sheet_warnings)

        file_report["sheets"].append(
            {
                "sheet_name": sheet_name,
                "row_count": sheet.max_row,
                "column_count": sheet.max_column,
                "header_row_used": header_row,
                "columns": columns,
                "data_hc_cost_center_source_column": cost_center_column,
                "preview_first_10_rows": preview_rows(sheet),
                "preview_truncated_to_columns": 20,
                "warnings": sheet_warnings,
            }
        )

    workbook.close()
    file_report["warnings"] = file_warnings
    return file_report, file_warnings


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def write_markdown(path: Path, payload: dict[str, Any]) -> None:
    lines: list[str] = [
        "# Data Inventory",
        "",
        f"- Input directory: `{payload['input_dir']}`",
        f"- Excel files found: {payload['summary']['excel_file_count']}",
        f"- Financial report files: {payload['summary']['financial_report_count']}",
        f"- Warning count: {payload['summary']['warning_count']}",
    ]

    latest = payload["summary"].get("latest_financial_report")
    if latest:
        lines.append(f"- Latest financial report: `{latest['file_name']}`")
    else:
        lines.append("- Latest financial report: not found")

    lines.extend(["", "## Files", ""])
    for file_report in payload["files"]:
        lines.extend(
            [
                f"### {file_report['file_name']}",
                "",
                f"- Size: {file_report['file_size']} bytes",
                f"- Type: {file_report['file_type']}",
                f"- Sheets: {', '.join(file_report.get('sheet_names', []))}",
            ]
        )
        if file_report.get("report_year"):
            lines.extend(
                [
                    f"- Report year: {file_report['report_year']}",
                    f"- Report month: {file_report['report_month']}",
                    f"- Version: {file_report['version_text']}",
                ]
            )
        if file_report["warnings"]:
            lines.append("- Warnings:")
            for warning in file_report["warnings"]:
                lines.append(f"  - {warning}")
        lines.append("")

        for sheet in file_report["sheets"]:
            lines.extend(
                [
                    f"#### Sheet: {sheet['sheet_name']}",
                    "",
                    f"- Rows: {sheet['row_count']}",
                    f"- Columns: {sheet['column_count']}",
                    f"- Header row used: {sheet['header_row_used']}",
                ]
            )
            if sheet.get("data_hc_cost_center_source_column"):
                lines.append(
                    f"- Data HC Cost center source column: `{sheet['data_hc_cost_center_source_column']}`"
                )
            lines.append("- Columns:")
            for column in sheet["columns"]:
                lines.append(
                    f"  - `{column['original']}` -> `{column['normalized']}`"
                )
            lines.append("- Preview first 10 rows:")
            lines.append("")
            lines.append("```text")
            for row in sheet["preview_first_10_rows"]:
                lines.append(" | ".join(row))
            lines.append("```")
            lines.append("")

    lines.extend(["## Warnings", ""])
    if payload["warnings"]:
        for warning in payload["warnings"]:
            lines.append(f"- {warning}")
    else:
        lines.append("- None")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def build_inventory(input_dir: Path) -> dict[str, Any]:
    excel_files = sorted(
        [path for path in input_dir.rglob("*.xlsx") if not path.name.startswith("~$")],
        key=lambda item: str(item).lower(),
    )

    files: list[dict[str, Any]] = []
    warnings: list[str] = []
    for excel_file in excel_files:
        file_report, file_warnings = inspect_workbook(excel_file)
        files.append(file_report)
        warnings.extend(file_warnings)

    financial_reports = [
        item
        for item in files
        if item.get("file_type") == "financial_report_ytd" and item.get("snapshot_key")
    ]
    latest = None
    if financial_reports:
        latest = max(financial_reports, key=lambda item: item["snapshot_key"])

    return {
        "input_dir": str(input_dir),
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "summary": {
            "excel_file_count": len(excel_files),
            "financial_report_count": len(financial_reports),
            "latest_financial_report": latest,
            "warning_count": len(warnings),
        },
        "files": files,
        "warnings": warnings,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Inspect Excel files and write inventory reports.")
    parser.add_argument("--input-dir", default="Data", help="Input folder containing Excel files.")
    parser.add_argument("--output-dir", default="reports", help="Folder for JSON and Markdown reports.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)

    if not input_dir.exists() or not input_dir.is_dir():
        print(f"Input directory not found: {input_dir}", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    inventory = build_inventory(input_dir)

    json_path = output_dir / "data_inventory.json"
    md_path = output_dir / "data_inventory.md"
    write_json(json_path, inventory)
    write_markdown(md_path, inventory)

    latest = inventory["summary"].get("latest_financial_report")
    latest_name = latest["file_name"] if latest else "not found"

    print(f"Excel files found: {inventory['summary']['excel_file_count']}")
    print(f"Financial report files: {inventory['summary']['financial_report_count']}")
    print(f"Latest financial report: {latest_name}")
    print(f"Warnings: {inventory['summary']['warning_count']}")
    print(f"JSON report: {json_path}")
    print(f"Markdown report: {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
