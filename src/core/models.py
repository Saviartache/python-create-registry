"""Data models (value objects / DTOs) used across the application.

All models are immutable dataclasses to guarantee data integrity
and support clean function signatures.
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class ColumnMapping:
    """Maps source column names to destination column identifiers.

    Attributes:
        entries: Dict mapping source column name -> destination column
                 (either a header name or an Excel column letter).
    """

    entries: dict[str, str] = field(default_factory=dict)

    def __bool__(self) -> bool:
        return bool(self.entries)

    def __iter__(self):
        return iter(self.entries.items())

    def __len__(self) -> int:
        return len(self.entries)


@dataclass(frozen=True)
class TransferConfig:
    """Complete configuration for a single transfer operation.

    Attributes:
        source_rows: Raw rows read from the source file.
        source_headers: Column header names from the source file.
        header_row_index: Zero-based index of the header row in source.
        template_path: Path to the destination template file.
        mapping: Column mapping from source to destination.
        rows_per_file: Maximum rows per output file.
    """

    source_rows: list[tuple[Any, ...]]
    source_headers: list[str]
    header_row_index: int
    template_path: str
    mapping: ColumnMapping
    rows_per_file: int


@dataclass(frozen=True)
class FileResult:
    """Result of writing a single output file.

    Attributes:
        path: Path to the created file.
        row_count: Number of data rows written.
    """

    path: str
    row_count: int


@dataclass(frozen=True)
class ProcessingResult:
    """Aggregate result of the full transfer pipeline.

    Attributes:
        files: List of individual file results.
        total_rows: Total number of rows processed.
        message: Human-readable summary message.
    """

    files: list[FileResult] = field(default_factory=list)
    total_rows: int = 0
    message: str = ""
