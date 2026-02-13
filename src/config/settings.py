"""Application settings loaded from environment variables via python-dotenv.

Provides a single access point for all configurable parameters,
including sensitive data (tokens, passwords, API keys) that should
be stored in .env and never committed to version control.
"""

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    """Immutable application settings loaded from .env file.

    Usage:
        settings = Settings.load()
        print(settings.default_source_dir)
    """

    default_source_dir: str = "./"
    default_output_dir: str = "./output"
    rows_per_file: int = 50
    log_level: str = "INFO"

    # Sensitive / external service credentials (if needed in the future)
    api_token: str = ""
    api_base_url: str = ""

    @classmethod
    def load(cls, env_path: str | None = None) -> "Settings":
        """Load settings from .env file and environment variables.

        Args:
            env_path: Optional explicit path to .env file.
                      If None, searches in the project root.

        Returns:
            Populated Settings instance.
        """
        if env_path:
            load_dotenv(env_path)
        else:
            project_root = Path(__file__).resolve().parent.parent.parent
            load_dotenv(project_root / ".env")

        return cls(
            default_source_dir=os.getenv("DEFAULT_SOURCE_DIR", "./"),
            default_output_dir=os.getenv("DEFAULT_OUTPUT_DIR", "./output"),
            rows_per_file=int(os.getenv("ROWS_PER_FILE", "50")),
            log_level=os.getenv("LOG_LEVEL", "INFO"),
            api_token=os.getenv("API_TOKEN", ""),
            api_base_url=os.getenv("API_BASE_URL", ""),
        )
