"""Screen for selecting the source Excel file."""

import os

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Header, Footer, Label, DirectoryTree
from textual.containers import Container

from src.config.constants import FileConstants, UIConstants


class SourceFileScreen(Screen):
    """File browser to pick the source .xlsx file."""

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Label(UIConstants.SCREEN_SOURCE_FILE, classes="label"),
            DirectoryTree(UIConstants.DEFAULT_TREE_ROOT, id="source_tree"),
            classes="tree_container",
        )
        yield Footer()

    def on_directory_tree_file_selected(
        self, event: DirectoryTree.FileSelected
    ) -> None:
        path = str(event.path)

        if not os.path.exists(path) or not path.endswith(
            FileConstants.SUPPORTED_EXTENSIONS[0]
        ):
            self.app.notify(UIConstants.MSG_SELECT_XLSX, severity="error")
            return

        try:
            rows = self.app.reader.read_rows(path)
            self.app.source_path = path
            self.app.source_rows = rows

            from src.ui.screens.header_selection import HeaderSelectionScreen

            self.app.push_screen(HeaderSelectionScreen(rows))
        except Exception as exc:
            self.app.notify(
                UIConstants.ERR_FILE_READ.format(error=exc), severity="error"
            )
