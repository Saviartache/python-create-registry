"""Concrete data processor: transforms source data and orchestrates chunked writing.

Single Responsibility: business logic for splitting and delegating writes.
Implements DataProcessor interface (Dependency Inversion).
Open/Closed: reader/writer are injected, so the processor can work
with any SpreadsheetReader/SpreadsheetWriter implementation.
"""

import math
import os
from typing import Any, Callable

from src.config.constants import UIConstants
from src.core.exceptions import InvalidConfigError
from src.core.interfaces import DataProcessor, SpreadsheetReader, SpreadsheetWriter
from src.core.models import (
    ColumnMapping,
    FileResult,
    ProcessingResult,
    TransferConfig,
)


class ChunkProcessor(DataProcessor):
    """Splits source data into chunks and writes each to a separate file.

    Dependencies are injected via constructor (Dependency Inversion).
    """

    def __init__(
        self,
        reader: SpreadsheetReader,
        writer: SpreadsheetWriter,
    ) -> None:
        self._reader = reader
        self._writer = writer

    def prepare_data(
        self,
        rows: list[tuple[Any, ...]],
        headers: list[str],
        header_row_index: int,
    ) -> list[dict[str, Any]]:
        """Convert raw tuples to column-keyed dicts, skipping empty rows."""
        data: list[dict[str, Any]] = []
        for row in rows[header_row_index + 1 :]:
            if not any(cell is not None for cell in row):
                continue
            row_dict = {
                headers[i]: (row[i] if i < len(row) else None)
                for i in range(len(headers))
            }
            data.append(row_dict)
        return data

    def process(
        self,
        config: TransferConfig,
        on_progress: Callable[[int, int], None] | None = None,
        on_status: Callable[[str], None] | None = None,
    ) -> ProcessingResult:
        """Execute the full transfer: prepare, chunk, write, report."""
        source_data = self.prepare_data(
            config.source_rows, config.source_headers, config.header_row_index
        )

        total_rows = len(source_data)
        if total_rows == 0:
            return ProcessingResult(message=UIConstants.MSG_NO_DATA)

        if config.rows_per_file <= 0:
            raise InvalidConfigError("rows_per_file must be positive")

        num_chunks = math.ceil(total_rows / config.rows_per_file)
        base_name, ext = os.path.splitext(config.template_path)

        if on_progress:
            on_progress(0, num_chunks)

        files: list[FileResult] = []

        for i in range(num_chunks):
            if on_status:
                on_status(
                    UIConstants.MSG_GENERATING_FILE.format(
                        current=i + 1, total=num_chunks
                    )
                )

            start = i * config.rows_per_file
            end = start + config.rows_per_file
            chunk = source_data[start:end]

            output_path = f"{base_name}_{i + 1}{ext}"
            count = self._writer.write_chunk(
                config.template_path, chunk, config.mapping, output_path
            )
            files.append(FileResult(path=output_path, row_count=count))

            if on_progress:
                on_progress(i + 1, num_chunks)

        message = UIConstants.MSG_DONE.format(count=len(files))
        return ProcessingResult(
            files=files, total_rows=total_rows, message=message
        )
