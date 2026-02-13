"""Application entry point.

Composes the dependency graph and launches the TUI.
All concrete implementations are wired here (Composition Root pattern),
keeping the rest of the application decoupled from specific implementations.
"""

from src.config.settings import Settings
from src.services.excel_reader import ExcelReader
from src.services.excel_writer import ExcelWriter
from src.services.data_processor import ChunkProcessor
from src.ui.app import ExcelTransferApp


def main() -> None:
    settings = Settings.load()

    reader = ExcelReader()
    writer = ExcelWriter()
    processor = ChunkProcessor(reader=reader, writer=writer)

    app = ExcelTransferApp(reader=reader, processor=processor)
    app.run()


if __name__ == "__main__":
    main()
