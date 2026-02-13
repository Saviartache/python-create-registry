"""Screen for mapping source columns to destination columns."""

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Header, Footer, Button, Input, Label, Select
from textual.containers import Container, Horizontal

from src.config.constants import ExcelConstants, UIConstants
from src.core.models import ColumnMapping


class MappingScreen(Screen):
    """Lets the user map each selected source column to a destination column."""

    def __init__(
        self, source_cols: list[str], dest_headers: list[str]
    ) -> None:
        super().__init__()
        self._source_cols = source_cols
        self._dest_headers = dest_headers

    def compose(self) -> ComposeResult:
        yield Header()
        yield Label(UIConstants.SCREEN_MAPPING, classes="label")

        options = self._build_options()

        with Container(classes="mapping_container"):
            for idx, col in enumerate(self._source_cols):
                with Horizontal(classes="mapping_row"):
                    yield Label(f"{col} ->", classes="map_label")
                    yield Select(
                        options,
                        prompt=UIConstants.SELECT_DEST_COLUMN,
                        id=f"map_{idx}",
                    )

        yield Container(
            Label(UIConstants.SCREEN_ROWS_PER_FILE, classes="label"),
            Input(
                value=str(ExcelConstants.DEFAULT_ROWS_PER_FILE),
                id="rows_per_file",
                type="integer",
            ),
            Button(
                UIConstants.BTN_START_PROCESSING,
                variant="success",
                id="start_btn",
            ),
            classes="action_container",
        )
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id != "start_btn":
            return

        mapping_entries = self._collect_mapping()
        if mapping_entries is None:
            return

        rows_per_file = self._parse_rows_per_file()
        if rows_per_file is None:
            return

        self.app.mapping = ColumnMapping(entries=mapping_entries)
        self.app.rows_per_file = rows_per_file

        from src.ui.screens.processing import ProcessingScreen

        self.app.push_screen(ProcessingScreen())

    # ── Private helpers ──────────────────────────────────────────

    def _build_options(self) -> list[tuple[str, str]]:
        """Build the options list for the Select widgets."""
        options: list[tuple[str, str]] = []
        if self._dest_headers:
            options.extend((h, h) for h in self._dest_headers)
        options.extend(
            (letter, letter) for letter in ExcelConstants.COLUMN_LETTERS
        )
        return options

    def _collect_mapping(self) -> dict[str, str] | None:
        """Validate and collect mapping from all Select widgets."""
        entries: dict[str, str] = {}
        for idx, col in enumerate(self._source_cols):
            sel = self.query_one(f"#map_{idx}", Select)
            if sel.value == Select.BLANK:
                self.app.notify(
                    UIConstants.MSG_MAP_COLUMN.format(col=col),
                    severity="error",
                )
                return None
            entries[col] = sel.value
        return entries

    def _parse_rows_per_file(self) -> int | None:
        """Validate and parse the rows-per-file input."""
        raw = self.query_one("#rows_per_file", Input).value
        try:
            value = int(raw)
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            self.app.notify(
                UIConstants.MSG_POSITIVE_NUMBER, severity="error"
            )
            return None
