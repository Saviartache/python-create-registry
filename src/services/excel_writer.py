"""Concrete spreadsheet writer implementation using openpyxl.

Single Responsibility: only handles writing data into Excel templates.
Implements SpreadsheetWriter interface (Dependency Inversion).
"""

from copy import copy
from typing import Any

from openpyxl import load_workbook
from openpyxl.cell import Cell
from openpyxl.utils import column_index_from_string

from src.config.constants import ExcelConstants
from src.core.exceptions import FileWriteError, TemplateLoadError
from src.core.interfaces import SpreadsheetWriter
from src.core.models import ColumnMapping


class ExcelWriter(SpreadsheetWriter):
    """Writes data chunks into copies of an Excel template."""

    def write_chunk(
        self,
        template_path: str,
        chunk_data: list[dict[str, Any]],
        mapping: ColumnMapping,
        output_path: str,
    ) -> int:
        """Write rows into a template copy and save to output_path."""
        wb, ws = self._load_template(template_path)
        header_map = self._build_header_map(ws)
        merged_map = self._build_merged_map(ws)
        template_row = ExcelConstants.TEMPLATE_ROW_INDEX

        current_row = template_row
        for row_data in chunk_data:
            for src_col, dest_target in mapping:
                col_idx = self._resolve_column_index(dest_target, header_map)
                if col_idx is None:
                    continue

                target_cell = self._get_target_cell(
                    ws, current_row, col_idx, merged_map
                )
                template_cell = ws.cell(row=template_row, column=col_idx)

                target_cell.value = row_data.get(src_col)
                self._copy_cell_style(template_cell, target_cell)

            self._apply_row_height(ws, current_row, template_row)
            current_row += 1

        try:
            wb.save(output_path)
        except Exception as exc:
            raise FileWriteError(
                f"Cannot save '{output_path}': {exc}", cause=exc
            ) from exc

        return len(chunk_data)

    # ── Private helpers ──────────────────────────────────────────

    @staticmethod
    def _load_template(path: str):
        """Load a workbook template; raise on failure."""
        try:
            wb = load_workbook(path)
            return wb, wb.active
        except Exception as exc:
            raise TemplateLoadError(
                f"Cannot load template '{path}': {exc}", cause=exc
            ) from exc

    @staticmethod
    def _build_header_map(ws) -> dict[str, int]:
        """Map header text -> column index from the first row."""
        header_map: dict[str, int] = {}
        for cell in ws[1]:
            if cell.value:
                header_map[str(cell.value)] = cell.column
        return header_map

    @staticmethod
    def _build_merged_map(ws) -> dict[tuple[int, int], str]:
        """Map (row, col) -> top-left coordinate for merged regions."""
        merged: dict[tuple[int, int], str] = {}
        for rng in ws.merged_cells.ranges:
            min_col, min_row, max_col, max_row = rng.bounds
            top_left = rng.start_cell.coordinate
            for r in range(min_row, max_row + 1):
                for c in range(min_col, max_col + 1):
                    merged[(r, c)] = top_left
        return merged

    @staticmethod
    def _resolve_column_index(
        dest_target: str, header_map: dict[str, int]
    ) -> int | None:
        """Resolve a destination target to a column index."""
        if dest_target in header_map:
            return header_map[dest_target]
        try:
            return column_index_from_string(dest_target)
        except Exception:
            return None

    @staticmethod
    def _get_target_cell(
        ws, row: int, col: int, merged_map: dict[tuple[int, int], str]
    ) -> Cell:
        """Return the correct cell, accounting for merged regions."""
        if (row, col) in merged_map:
            return ws[merged_map[(row, col)]]
        return ws.cell(row=row, column=col)

    @staticmethod
    def _copy_cell_style(source: Cell, target: Cell) -> None:
        """Copy all style attributes from one cell to another."""
        if not source.has_style:
            return
        if source.font:
            target.font = copy(source.font)
        if source.fill:
            target.fill = copy(source.fill)
        if source.border:
            target.border = copy(source.border)
        if source.alignment:
            target.alignment = copy(source.alignment)
        if source.number_format:
            target.number_format = source.number_format
        if source.protection:
            target.protection = copy(source.protection)

    @staticmethod
    def _apply_row_height(ws, current_row: int, template_row: int) -> None:
        """Copy row height from the template row if not already set."""
        if (
            current_row > ws.max_row
            or ws.row_dimensions[current_row].height is None
        ):
            if ws.row_dimensions[template_row].height:
                ws.row_dimensions[current_row].height = (
                    ws.row_dimensions[template_row].height
                )
