"""Screen for selecting which source columns to transfer."""

from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Header, Footer, Button, Label, SelectionList
from textual.containers import Container

from src.config.constants import UIConstants


class ColumnSelectionScreen(Screen):
    """Displays a checklist of source columns for the user to pick."""

    def __init__(self, headers: list[str]) -> None:
        super().__init__()
        self._headers = headers

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Label(UIConstants.SCREEN_COLUMN_SELECTION, classes="label"),
            SelectionList(
                *[(h, h) for h in self._headers], id="col_selection"
            ),
            Button(
                UIConstants.BTN_NEXT_TEMPLATE,
                variant="primary",
                id="next_btn",
            ),
            classes="main_container",
        )
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id != "next_btn":
            return

        selected = self.query_one(SelectionList).selected
        if not selected:
            self.app.notify(UIConstants.MSG_SELECT_COLUMN, severity="error")
            return

        self.app.selected_cols = selected

        from src.ui.screens.template_selection import TemplateSelectionScreen

        self.app.push_screen(TemplateSelectionScreen())
