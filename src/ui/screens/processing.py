"""Screen for displaying the processing progress."""

from textual.app import ComposeResult
from textual.message import Message
from textual.screen import Screen
from textual.widgets import Header, Footer, Button, Label, ProgressBar
from textual.containers import Container

from src.config.constants import UIConstants
from src.core.models import TransferConfig


class _UpdateProgress(Message):
    """Internal message to update the progress bar."""

    def __init__(self, current: int, total: int) -> None:
        super().__init__()
        self.current = current
        self.total = total


class _UpdateStatus(Message):
    """Internal message to update the status label."""

    def __init__(self, text: str) -> None:
        super().__init__()
        self.text = text


class _ProcessingDone(Message):
    """Internal message signalling that processing is complete."""

    def __init__(self, text: str) -> None:
        super().__init__()
        self.text = text


class ProcessingScreen(Screen):
    """Shows a progress bar and status while files are being generated."""

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Label(UIConstants.SCREEN_PROCESSING, classes="label"),
            ProgressBar(total=100, id="progress"),
            Label("", id="status_label"),
            Button(UIConstants.BTN_CLOSE, id="close_btn", disabled=True),
            classes="main_container",
        )
        yield Footer()

    def on_mount(self) -> None:
        self.run_worker(self._process_files, thread=True)

    # ── Background worker ────────────────────────────────────────

    def _process_files(self) -> None:
        config = TransferConfig(
            source_rows=self.app.source_rows,
            source_headers=self.app.source_headers,
            header_row_index=self.app.header_row_idx,
            template_path=self.app.dest_path,
            mapping=self.app.mapping,
            rows_per_file=self.app.rows_per_file,
        )

        try:
            result = self.app.processor.process(
                config,
                on_progress=lambda cur, tot: self.post_message(
                    _UpdateProgress(cur, tot)
                ),
                on_status=lambda txt: self.post_message(_UpdateStatus(txt)),
            )
            self.post_message(_ProcessingDone(result.message))
        except Exception as exc:
            self.post_message(_ProcessingDone(f"Ошибка: {exc}"))

    # ── Message handlers ─────────────────────────────────────────

    def on__update_progress(self, message: _UpdateProgress) -> None:
        self.query_one(ProgressBar).update(
            progress=message.current, total=message.total
        )

    def on__update_status(self, message: _UpdateStatus) -> None:
        self.query_one("#status_label", Label).update(message.text)

    def on__processing_done(self, message: _ProcessingDone) -> None:
        self.query_one("#status_label", Label).update(message.text)
        self.query_one("#close_btn", Button).disabled = False
        self.app.notify(UIConstants.MSG_PROCESSING_COMPLETE)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "close_btn":
            self.app.exit()
