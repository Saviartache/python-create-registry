"""Custom exception hierarchy for the application.

Single Responsibility: each exception type represents
one specific category of failure.
"""


class AppError(Exception):
    """Base exception for all application errors."""

    def __init__(self, message: str = "", cause: Exception | None = None) -> None:
        self.cause = cause
        super().__init__(message)


class FileReadError(AppError):
    """Raised when a source file cannot be read."""


class FileWriteError(AppError):
    """Raised when an output file cannot be written."""


class TemplateLoadError(AppError):
    """Raised when a template file cannot be loaded or is invalid."""


class InvalidConfigError(AppError):
    """Raised when configuration or user input is invalid."""
