"""Data loading: config merging, database connection, and view loading."""

import logging
import sqlite3
from pathlib import Path

import pandas as pd
import yaml

logger = logging.getLogger(__name__)


# =============================================================================
# Configuration
# =============================================================================

def _deep_merge(base: dict, override: dict) -> dict:
    """Recursively merge override into base, returning a new dict."""
    merged = base.copy()
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def load_config(base_path: str = "config/config.yaml",
                local_path: str = "config/config.local.yaml") -> dict:
    """
    Load and merge base + local configuration files.

    The local config overrides the base config. This allows machine-specific
    paths (DB, results folder) to be set per-machine without touching the
    committed config.

    Args:
        base_path: Path to the committed base config.
        local_path: Path to the gitignored local config.

    Returns:
        Merged configuration dictionary.

    Raises:
        FileNotFoundError: If config.local.yaml is missing.
        ValueError: If required keys (database.path, paths.results) are null.
    """
    base_file = Path(base_path)
    local_file = Path(local_path)

    if not base_file.exists():
        raise FileNotFoundError(f"Base config not found: {base_file.resolve()}")

    with open(base_file, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    if not local_file.exists():
        raise FileNotFoundError(
            f"Local config not found: {local_file.resolve()}\n"
            "  → Copy config/config.local.example.yaml → config/config.local.yaml\n"
            "  → Fill in your database path and results folder path."
        )

    with open(local_file, "r", encoding="utf-8") as f:
        local = yaml.safe_load(f) or {}

    config = _deep_merge(config, local)

    # Validate required fields
    db_path = config.get("database", {}).get("path")
    results_path = config.get("paths", {}).get("results")

    if not db_path:
        raise ValueError(
            "database.path is not set in config.local.yaml.\n"
            "  → Add: database:\n  →         path: /path/to/dbaasp.sqlite"
        )
    if not results_path:
        raise ValueError(
            "paths.results is not set in config.local.yaml.\n"
            "  → Add: paths:\n  →         results: /path/to/results/folder/"
        )

    logger.info("Configuration loaded successfully.")
    logger.debug("Database: %s", db_path)
    logger.debug("Results:  %s", results_path)
    return config


# =============================================================================
# Database Connection
# =============================================================================

def connect_db(path: str) -> sqlite3.Connection:
    """
    Open a read-only SQLite connection.

    Args:
        path: Absolute or relative path to the .sqlite file.

    Returns:
        sqlite3.Connection object.

    Raises:
        FileNotFoundError: If the file does not exist (e.g. Drive not synced).
    """
    db_file = Path(path)
    if not db_file.exists():
        raise FileNotFoundError(
            f"Database not found at: {db_file.resolve()}\n"
            "  → Make sure Google Drive is mounted and fully synced on this machine.\n"
            "  → Or update database.path in config.local.yaml to the correct location."
        )
    conn = sqlite3.connect(str(db_file))
    logger.info("Connected to database: %s", db_file.resolve())
    return conn


# =============================================================================
# Data Loading
# =============================================================================

def load_training_view(conn: sqlite3.Connection, view_name: str) -> pd.DataFrame:
    """
    Load the ML training view from the database into a DataFrame.

    Adds a sequential row_id index (1-based) for traceability.

    Args:
        conn: Active SQLite connection.
        view_name: Name of the SQL view to query.

    Returns:
        DataFrame with row_id as index.

    Raises:
        ValueError: If the view is empty or does not exist.
    """
    query = f"SELECT * FROM {view_name}"  # noqa: S608
    logger.info("Loading view: %s", view_name)

    df = pd.read_sql(query, conn)

    if df.empty:
        raise ValueError(
            f"View '{view_name}' returned no rows. "
            "Check that the database is correct and the view exists."
        )

    df.insert(0, "row_id", range(1, len(df) + 1))
    df = df.set_index("row_id")

    logger.info("Loaded %d rows, %d columns from '%s'.", len(df), len(df.columns), view_name)
    return df
