"""Concrete spreadsheet reader implementation using openpyxl.

Single Responsibility: only handles reading data from Excel files.
Implements SpreadsheetReader interface (Dependency Inversion).
"""

from typing import Any

from openpyxl import load_workbook

from src.config.constants import ExcelConstants
from src.core.exceptions import FileReadError
from src.core.interfaces import SpreadsheetReader


class ExcelReader(SpreadsheetReader):
    """Reads data from .xlsx files via openpyxl."""

    def read_rows(self, path: str) -> list[tuple[Any, ...]]:
        """Read all rows from an Excel workbook.

        Opens the file in data-only mode so formulas resolve to values.
        """
        try:
            wb = load_workbook(path, data_only=True)
            ws = wb.active
            rows = list(ws.iter_rows(values_only=True))
            wb.close()
            return rows
        except Exception as exc:
            raise FileReadError(
                f"Cannot read file '{path}': {exc}", cause=exc
            ) from exc

    def extract_headers(
        self, rows: list[tuple[Any, ...]], header_row_index: int
    ) -> list[str]:
        """Extract header names, replacing None values with placeholder names."""
        if not rows or header_row_index >= len(rows):
            return []

        row = rows[header_row_index]
        prefix = ExcelConstants.PLACEHOLDER_COLUMN_PREFIX
        return [
            str(h) if h is not None else f"{prefix}{i + 1}"
            for i, h in enumerate(row)
        ]
