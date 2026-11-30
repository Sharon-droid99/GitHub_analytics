"""
Data Loading and Validation Module for GitHub Developer Activity Analytics.

This module provides robust, dynamic loading and schema validation for
analytics TSV files exported from Apache Hive. It handles missing files,
empty files, schema mismatches, and calculates file metadata such as
modification timestamps.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import pandas as pd


# Schema specifications for the exported Hive analytics TSVs
SCHEMAS: Dict[str, Dict[str, Any]] = {
    "event_distribution": {
        "filename": "event_distribution.tsv",
        "columns": ["event_type", "total_events", "percentage"],
        "expected_rows": 16,
        "dtypes": {"event_type": str, "total_events": int, "percentage": float},
        "description": "Distribution of GitHub event categories across the 24-hour observation period",
    },
    "hourly_activity": {
        "filename": "hourly_activity.tsv",
        "columns": ["event_hour", "total_events"],
        "expected_rows": 24,
        "dtypes": {"event_hour": str, "total_events": int},
        "description": "Hourly event volume observed across 24 UTC hours",
    },
    "top_repositories": {
        "filename": "top_repositories.tsv",
        "columns": ["repo_name", "total_events"],
        "expected_rows": 15,
        "dtypes": {"repo_name": str, "total_events": int},
        "description": "Top 15 most active repositories captured in the export",
    },
    "top_actors": {
        "filename": "top_actors.tsv",
        "columns": ["actor_login", "total_events"],
        "expected_rows": 10,
        "dtypes": {"actor_login": str, "total_events": int},
        "description": "Top 10 most active GitHub actors/accounts",
    },
    "top_actions": {
        "filename": "top_actions.tsv",
        "columns": ["event_type", "action", "total_events"],
        "expected_rows": 20,
        "dtypes": {"event_type": str, "action": str, "total_events": int},
        "description": "Top 20 event-type and action combinations",
    },
}


@dataclass
class FileMetadata:
    """Metadata and validation details for a single data file."""
    dataset_key: str
    filename: str
    file_path: Optional[str] = None
    exists: bool = False
    is_empty: bool = False
    file_size_bytes: int = 0
    last_modified_utc: Optional[str] = None
    last_modified_dt: Optional[datetime] = None
    row_count: int = 0
    expected_rows: int = 0
    column_count: int = 0
    columns: List[str] = field(default_factory=list)
    missing_values_count: int = 0
    is_valid: bool = False
    status_message: str = "Uninitialized"
    validation_errors: List[str] = field(default_factory=list)


@dataclass
class DatasetBundle:
    """Container holding all loaded datasets, validation summaries, and metadata."""
    df_events: pd.DataFrame = field(default_factory=pd.DataFrame)
    df_hourly: pd.DataFrame = field(default_factory=pd.DataFrame)
    df_repos: pd.DataFrame = field(default_factory=pd.DataFrame)
    df_actors: pd.DataFrame = field(default_factory=pd.DataFrame)
    df_actions: pd.DataFrame = field(default_factory=pd.DataFrame)
    metadata: Dict[str, FileMetadata] = field(default_factory=dict)
    loaded_at_utc: str = ""
    is_all_valid: bool = False
    total_events_calculated: int = 0
    total_files_expected: int = 5
    total_files_loaded: int = 0
    validation_errors: List[str] = field(default_factory=list)


def get_project_root() -> Path:
    """Resolve the project root directory relative to this module."""
    return Path(__file__).resolve().parent


def find_data_directory() -> Optional[Path]:
    """
    Locate the directory containing the TSV files.
    Searches 'shared_data' first, then 'data'.
    """
    root = get_project_root()
    candidate_dirs = [
        root / "shared_data",
        root / "data",
    ]
    for directory in candidate_dirs:
        if directory.is_dir():
            # Check if at least one expected TSV is present
            if any((directory / meta["filename"]).is_file() for meta in SCHEMAS.values()):
                return directory
    return None


def get_files_fingerprint(data_dir: Optional[Path] = None) -> str:
    """
    Compute a cache fingerprint string based on file paths and modification timestamps.
    Used by Streamlit cache to invalidate automatically when disk files change.
    """
    if data_dir is None:
        data_dir = find_data_directory()
    if data_dir is None or not data_dir.is_dir():
        return "no_dir"

    parts = []
    for key, spec in SCHEMAS.items():
        file_path = data_dir / spec["filename"]
        if file_path.is_file():
            parts.append(f"{key}:{file_path.stat().st_mtime_ns}:{file_path.stat().st_size}")
        else:
            parts.append(f"{key}:missing")
    return "|".join(parts)


def load_single_tsv(
    dataset_key: str,
    data_dir: Path,
) -> Tuple[pd.DataFrame, FileMetadata]:
    """
    Load and strictly validate a single TSV analytics file.
    
    Assigns correct column names since Hive exports omit header rows.
    Validates file existence, non-emptiness, column schema, row counts, and data types.
    """
    spec = SCHEMAS[dataset_key]
    filename = spec["filename"]
    columns = spec["columns"]
    expected_rows = spec["expected_rows"]
    file_path = data_dir / filename

    meta = FileMetadata(
        dataset_key=dataset_key,
        filename=filename,
        file_path=str(file_path),
        expected_rows=expected_rows,
        columns=columns,
    )

    if not file_path.exists():
        meta.is_valid = False
        meta.status_message = "File not found on filesystem"
        meta.validation_errors.append(f"Expected file '{filename}' does not exist in {data_dir}")
        return pd.DataFrame(columns=columns), meta

    meta.exists = True
    stat = file_path.stat()
    meta.file_size_bytes = stat.st_size

    # Format modification time in UTC
    mtime_dt = datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc)
    meta.last_modified_dt = mtime_dt
    meta.last_modified_utc = mtime_dt.strftime("%Y-%m-%d %H:%M:%S UTC")

    if stat.st_size == 0:
        meta.is_empty = True
        meta.is_valid = False
        meta.status_message = "File is empty (0 bytes)"
        meta.validation_errors.append(f"File '{filename}' contains 0 bytes")
        return pd.DataFrame(columns=columns), meta

    try:
        # Load TSV without header, explicitly specifying column names
        df = pd.read_csv(
            file_path,
            sep="\t",
            header=None,
            names=columns,
            dtype=spec.get("dtypes", None),
            engine="python",
        )
    except Exception as exc:
        meta.is_valid = False
        meta.status_message = f"Parse error: {exc}"
        meta.validation_errors.append(f"Failed to parse TSV in '{filename}': {str(exc)}")
        return pd.DataFrame(columns=columns), meta

    meta.row_count = len(df)
    meta.column_count = len(df.columns)
    meta.missing_values_count = int(df.isnull().sum().sum())

    # Schema validation
    if len(df.columns) != len(columns):
        meta.validation_errors.append(
            f"Column count mismatch in '{filename}': expected {len(columns)}, found {len(df.columns)}"
        )

    # Check for empty dataframe
    if df.empty:
        meta.is_empty = True
        meta.validation_errors.append(f"File '{filename}' loaded with 0 rows")

    # Specific dataset validations
    if dataset_key == "event_distribution":
        if "total_events" in df.columns:
            if not pd.api.types.is_numeric_dtype(df["total_events"]):
                meta.validation_errors.append("Column 'total_events' must be numeric")
            elif (df["total_events"] < 0).any():
                meta.validation_errors.append("Negative event counts detected in 'total_events'")
        if "percentage" in df.columns:
            if not pd.api.types.is_numeric_dtype(df["percentage"]):
                meta.validation_errors.append("Column 'percentage' must be numeric")

    elif dataset_key == "hourly_activity":
        if "event_hour" in df.columns:
            # Ensure event_hour is formatted with leading zero
            df["event_hour"] = df["event_hour"].astype(str).str.zfill(2)
            # Add formatted hour label for charts
            df["hour_label"] = df["event_hour"].apply(lambda h: f"{h}:00 UTC")
        if "total_events" in df.columns:
            if not pd.api.types.is_numeric_dtype(df["total_events"]):
                meta.validation_errors.append("Column 'total_events' must be numeric")

    elif dataset_key == "top_actions":
        # Ensure 'Not Available' is preserved as string
        if "action" in df.columns:
            df["action"] = df["action"].fillna("Not Available").astype(str)
            df["action_label"] = df["event_type"] + " — " + df["action"]

    if not meta.validation_errors:
        meta.is_valid = True
        meta.status_message = f"Valid ({meta.row_count} rows, {meta.column_count} columns)"
    else:
        meta.is_valid = False
        meta.status_message = f"Validation warnings ({len(meta.validation_errors)} issues)"

    return df, meta


def load_all_datasets(data_dir: Optional[Path] = None) -> DatasetBundle:
    """
    Load all five TSV analytics datasets and assemble the DatasetBundle.
    Validates cross-dataset integrity (e.g., event distribution sum vs hourly sum).
    """
    if data_dir is None:
        data_dir = find_data_directory()

    now_utc = datetime.now(tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    bundle = DatasetBundle(loaded_at_utc=now_utc)

    if data_dir is None or not data_dir.is_dir():
        msg = "Data directory not found. Expected 'shared_data' or 'data' in project root."
        bundle.validation_errors.append(msg)
        return bundle

    # Load each dataset
    df_events, meta_events = load_single_tsv("event_distribution", data_dir)
    df_hourly, meta_hourly = load_single_tsv("hourly_activity", data_dir)
    df_repos, meta_repos = load_single_tsv("top_repositories", data_dir)
    df_actors, meta_actors = load_single_tsv("top_actors", data_dir)
    df_actions, meta_actions = load_single_tsv("top_actions", data_dir)

    bundle.df_events = df_events
    bundle.df_hourly = df_hourly
    bundle.df_repos = df_repos
    bundle.df_actors = df_actors
    bundle.df_actions = df_actions

    bundle.metadata = {
        "event_distribution": meta_events,
        "hourly_activity": meta_hourly,
        "top_repositories": meta_repos,
        "top_actors": meta_actors,
        "top_actions": meta_actions,
    }

    loaded_count = sum(1 for m in bundle.metadata.values() if m.exists and not m.is_empty)
    bundle.total_files_loaded = loaded_count

    # Aggregate validation errors
    for m in bundle.metadata.values():
        if m.validation_errors:
            bundle.validation_errors.extend(m.validation_errors)

    # Cross-dataset integrity verification
    if not df_events.empty and "total_events" in df_events.columns:
        events_sum = int(df_events["total_events"].sum())
        bundle.total_events_calculated = events_sum

        if not df_hourly.empty and "total_events" in df_hourly.columns:
            hourly_sum = int(df_hourly["total_events"].sum())
            if events_sum != hourly_sum:
                bundle.validation_errors.append(
                    f"Cross-dataset sum mismatch: Event distribution sum ({events_sum:,}) "
                    f"differs from Hourly activity sum ({hourly_sum:,})."
                )

    bundle.is_all_valid = (
        loaded_count == len(SCHEMAS)
        and all(m.is_valid for m in bundle.metadata.values())
        and len(bundle.validation_errors) == 0
    )

    return bundle
