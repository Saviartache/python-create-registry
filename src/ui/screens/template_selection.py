"""Screen for selecting the destination template file."""

import os

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Header, Footer, Label, DirectoryTree
from textual.containers import Container

from src.config.constants import FileConstants, UIConstants


class TemplateSelectionScreen(Screen):
    """File browser to pick the destination .xlsx template."""

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Label(UIConstants.SCREEN_TEMPLATE_FILE, classes="label"),
            DirectoryTree(UIConstants.DEFAULT_TREE_ROOT, id="dest_tree"),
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
            dest_rows = self.app.reader.read_rows(path)
            dest_headers = (
                [str(x) for x in dest_rows[0] if x is not None]
                if dest_rows
                else []
            )
            self.app.dest_path = path
            self.app.dest_headers = dest_headers

            from src.ui.screens.mapping import MappingScreen

            self.app.push_screen(
                MappingScreen(self.app.selected_cols, dest_headers)
            )
        except Exception as exc:
            self.app.notify(
                UIConstants.ERR_TEMPLATE_READ.format(error=exc),
                severity="error",
            )
