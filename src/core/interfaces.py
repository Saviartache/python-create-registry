"""Abstract base classes defining contracts for all major components.

Applying the Dependency Inversion Principle (SOLID-D):
high-level modules (UI, processing) depend on these abstractions,
not on concrete implementations.

Interface Segregation (SOLID-I):
each interface covers a single cohesive responsibility.
"""

from abc import ABC, abstractmethod
from typing import Any

from src.core.models import ColumnMapping, ProcessingResult, TransferConfig


class SpreadsheetReader(ABC):
    """Contract for reading spreadsheet data."""

    @abstractmethod
    def read_rows(self, path: str) -> list[tuple[Any, ...]]:
        """Read all rows from a spreadsheet file.

        Args:
            path: Path to the spreadsheet file.

        Returns:
            List of row tuples containing cell values.

        Raises:
            FileReadError: If the file cannot be read.
        """

    @abstractmethod
    def extract_headers(
        self, rows: list[tuple[Any, ...]], header_row_index: int
    ) -> list[str]:
        """Extract header names from a specific row.

        Args:
            rows: All rows from the spreadsheet.
            header_row_index: Zero-based index of the header row.

        Returns:
            List of header column names.
        """


class SpreadsheetWriter(ABC):
    """Contract for writing data into a spreadsheet template."""

    @abstractmethod
    def write_chunk(
        self,
        template_path: str,
        chunk_data: list[dict[str, Any]],
        mapping: ColumnMapping,
        output_path: str,
    ) -> int:
        """Write a chunk of data rows into a copy of the template.

        Args:
            template_path: Path to the template spreadsheet.
            chunk_data: List of row dicts keyed by source column names.
            mapping: Column mapping configuration.
            output_path: Where to save the resulting file.

        Returns:
            Number of rows written.

        Raises:
            TemplateLoadError: If the template cannot be loaded.
            FileWriteError: If the output cannot be saved.
        """


class DataProcessor(ABC):
    """Contract for transforming and splitting source data into output files."""

    @abstractmethod
    def prepare_data(
        self,
        rows: list[tuple[Any, ...]],
        headers: list[str],
        header_row_index: int,
    ) -> list[dict[str, Any]]:
        """Convert raw rows into a list of column-keyed dicts.

        Args:
            rows: Raw row tuples from the spreadsheet.
            headers: Column names.
            header_row_index: Index of the header row (data starts after it).

        Returns:
            List of dictionaries {column_name: value}.
        """

    @abstractmethod
    def process(
        self,
        config: TransferConfig,
        on_progress: "callable[[int, int], None] | None" = None,
        on_status: "callable[[str], None] | None" = None,
    ) -> ProcessingResult:
        """Execute the full transfer pipeline.

        Args:
            config: Complete transfer configuration.
            on_progress: Optional callback(current, total) for progress updates.
            on_status: Optional callback(message) for status messages.

        Returns:
            ProcessingResult with created file details.
        """
