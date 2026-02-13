"""Screen for identifying the header row in the source file."""

from typing import Any

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Header, Footer, Button, Label, DataTable
from textual.containers import Container, Horizontal

from src.config.constants import UIConstants


class HeaderSelectionScreen(Screen):
    """Lets the user browse rows to identify which one is the header."""

    def __init__(self, rows: list[tuple[Any, ...]]) -> None:
        super().__init__()
        self._rows = rows
        self._current_idx = 0

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Label(
                UIConstants.SCREEN_HEADER_SELECTION.format(
                    row=self._current_idx + 1
                ),
                classes="label",
            ),
            DataTable(id="preview_table"),
            Horizontal(
                Button(
                    UIConstants.BTN_YES_USE_ROW,
                    variant="success",
                    id="yes_btn",
                ),
                Button(
                    UIConstants.BTN_NEXT_ROW,
                    variant="primary",
                    id="next_btn",
                ),
                Button(
                    UIConstants.BTN_PREV_ROW,
                    variant="warning",
                    id="prev_btn",
                ),
                classes="btn_container",
            ),
            classes="main_container",
        )
        yield Footer()

    def on_mount(self) -> None:
        self._update_preview()

    # ── Event handlers ───────────────────────────────────────────

    def on_button_pressed(self, event: Button.Pressed) -> None:
        handler = {
            "yes_btn": self._confirm_header,
            "next_btn": self._next_row,
            "prev_btn": self._prev_row,
        }.get(event.button.id)

        if handler:
            handler()

    # ── Private ──────────────────────────────────────────────────

    def _confirm_header(self) -> None:
        headers = self.app.reader.extract_headers(
            self._rows, self._current_idx
        )
        self.app.source_headers = headers
        self.app.header_row_idx = self._current_idx

        from src.ui.screens.column_selection import ColumnSelectionScreen

        self.app.push_screen(ColumnSelectionScreen(headers))

    def _next_row(self) -> None:
        if self._current_idx < len(self._rows) - 1:
            self._current_idx += 1
            self._refresh_label()
            self._update_preview()
        else:
            self.app.notify(UIConstants.MSG_NO_MORE_ROWS, severity="warning")

    def _prev_row(self) -> None:
        if self._current_idx > 0:
            self._current_idx -= 1
            self._refresh_label()
            self._update_preview()
        else:
            self.app.notify(UIConstants.MSG_FIRST_ROW, severity="warning")

    def _refresh_label(self) -> None:
        self.query_one(Label).update(
            UIConstants.SCREEN_HEADER_SELECTION.format(
                row=self._current_idx + 1
            )
        )

    def _update_preview(self) -> None:
        table = self.query_one(DataTable)
        table.clear(columns=True)

        if not self._rows:
            return

        row = self._rows[self._current_idx]
        table.add_columns(*[f"Col {i + 1}" for i in range(len(row))])
        table.add_row(*[str(x) if x is not None else "" for x in row])
