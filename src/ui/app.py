"""Main Textual application class.

Serves as the composition root: wires together services (reader, writer,
processor) and holds transient state passed between screens.

Dependency Inversion: the App depends on abstract interfaces; concrete
implementations are injected at construction time.
"""

from typing import Any

from textual.app import App

from src.config.constants import UIConstants
from src.core.interfaces import DataProcessor, SpreadsheetReader
from src.core.models import ColumnMapping
from src.ui.screens.source_file import SourceFileScreen
from src.ui.styles import APP_CSS


class ExcelTransferApp(App):
    """Root application that manages screen navigation and shared state."""

    CSS = APP_CSS
    TITLE = UIConstants.APP_TITLE

    def __init__(
        self,
        reader: SpreadsheetReader,
        processor: DataProcessor,
    ) -> None:
        super().__init__()
        # Injected dependencies (abstractions, not concretions)
        self.reader: SpreadsheetReader = reader
        self.processor: DataProcessor = processor

        # Transient state shared across screens
        self.source_path: str = ""
        self.source_rows: list[tuple[Any, ...]] = []
        self.source_headers: list[str] = []
        self.header_row_idx: int = 0
        self.selected_cols: list[str] = []
        self.dest_path: str = ""
        self.dest_headers: list[str] = []
        self.mapping: ColumnMapping = ColumnMapping()
        self.rows_per_file: int = 50

    def on_mount(self) -> None:
        self.push_screen(SourceFileScreen())
