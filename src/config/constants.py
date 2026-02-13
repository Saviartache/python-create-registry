"""Centralized constants for the entire project.

All magic numbers, default values, UI labels, and configuration defaults
are defined here for single-point-of-change management.
"""

import string


class FileConstants:
    """File-related constants."""

    SUPPORTED_EXTENSIONS: tuple[str, ...] = (".xlsx",)
    DEFAULT_OUTPUT_SUFFIX: str = "_{index}"


class ExcelConstants:
    """Excel processing constants."""

    TEMPLATE_ROW_INDEX: int = 2
    DEFAULT_HEADER_ROW_INDEX: int = 0
    HEADER_PREVIEW_LIMIT: int = 5
    DEFAULT_ROWS_PER_FILE: int = 50
    PLACEHOLDER_COLUMN_PREFIX: str = "Column_"
    COLUMN_LETTERS: list[str] = list(string.ascii_uppercase)


class UIConstants:
    """User interface labels and messages."""

    APP_TITLE: str = "Excel Transfer Tool"

    # Screen titles
    SCREEN_SOURCE_FILE: str = "Выберите исходный файл Excel:"
    SCREEN_HEADER_SELECTION: str = "Это строка заголовка? (Строка {row})"
    SCREEN_COLUMN_SELECTION: str = "Выберите колонки для переноса:"
    SCREEN_TEMPLATE_FILE: str = "Выберите файл шаблона (куда вставлять):"
    SCREEN_MAPPING: str = "Сопоставьте колонки источника и назначения"
    SCREEN_ROWS_PER_FILE: str = "Строк в файле:"
    SCREEN_PROCESSING: str = "Обработка..."

    # Button labels
    BTN_YES_USE_ROW: str = "Да, использовать эту строку"
    BTN_NEXT_ROW: str = "Нет, следующая"
    BTN_PREV_ROW: str = "Нет, предыдущая"
    BTN_NEXT_TEMPLATE: str = "Далее: Выбор шаблона"
    BTN_START_PROCESSING: str = "Начать обработку"
    BTN_CLOSE: str = "Закрыть"

    # Select prompts
    SELECT_DEST_COLUMN: str = "Выберите колонку назначения"

    # Status messages
    MSG_NO_MORE_ROWS: str = "Больше нет строк."
    MSG_FIRST_ROW: str = "Уже на первой строке."
    MSG_SELECT_COLUMN: str = "Пожалуйста, выберите хотя бы одну колонку."
    MSG_MAP_COLUMN: str = "Пожалуйста, укажите соответствие для {col}"
    MSG_POSITIVE_NUMBER: str = "Количество строк должно быть положительным числом"
    MSG_SELECT_XLSX: str = "Пожалуйста, выберите корректный файл .xlsx"
    MSG_NO_DATA: str = "Нет данных для обработки."
    MSG_GENERATING_FILE: str = "Генерация файла {current}/{total}..."
    MSG_DONE: str = "Готово! Создано файлов: {count}."
    MSG_PROCESSING_COMPLETE: str = "Обработка завершена!"

    # Error messages
    ERR_FILE_READ: str = "Ошибка чтения файла: {error}"
    ERR_TEMPLATE_READ: str = "Ошибка чтения шаблона: {error}"
    ERR_TEMPLATE_LOAD: str = "Ошибка загрузки шаблона: {error}"

    # Directory tree root
    DEFAULT_TREE_ROOT: str = "./"
