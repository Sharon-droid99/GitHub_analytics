"""
Shared utilities, navigation components, and quick-export helpers for views.
"""

from __future__ import annotations

import io
import json
import zipfile
from typing import Any, Callable, Dict, List, Optional

import pandas as pd
import streamlit as st

from data_loader import DatasetBundle, get_files_fingerprint, load_all_datasets
from styles import render_executive_header


@st.cache_data(show_spinner=False)
def load_bundle_cached(fingerprint: str) -> DatasetBundle:
    """Load and validate all datasets, cached by disk fingerprint."""
    return load_all_datasets()


def get_dataset_bundle() -> DatasetBundle:
    """Get the current loaded DatasetBundle."""
    fingerprint = get_files_fingerprint()
    return load_bundle_cached(fingerprint)


def render_view_header(bundle: DatasetBundle) -> None:
    """Render the standard executive header across views."""
    st.markdown(
        render_executive_header(
            date_str="25 November 2026",
            timezone_str="UTC",
            record_count=bundle.total_events_calculated,
            reload_time_str=bundle.loaded_at_utc,
        ),
        unsafe_allow_html=True,
    )


def render_quick_export(
    df: pd.DataFrame,
    filename_base: str,
    title: str = "Export This Dataset",
) -> None:
    """Render inline quick-export buttons for CSV, TSV, and JSON formats."""
    if df.empty:
        return

    st.markdown(
        f"""
        <div style="margin-top: 1.5rem; margin-bottom: 0.5rem; padding-top: 1rem; border-top: 1px solid #e2e8f0;">
            <div style="font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: #64748b; margin-bottom: 0.5rem;">
                {title} ({len(df)} records)
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3, _ = st.columns([1, 1, 1, 2])

    with col1:
        st.download_button(
            label="Download CSV",
            data=df.to_csv(index=False),
            file_name=f"{filename_base}.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with col2:
        st.download_button(
            label="Download TSV",
            data=df.to_csv(index=False, sep="\t"),
            file_name=f"{filename_base}.tsv",
            mime="text/tab-separated-values",
            use_container_width=True,
        )

    with col3:
        st.download_button(
            label="Download JSON",
            data=df.to_json(orient="records", indent=2),
            file_name=f"{filename_base}.json",
            mime="application/json",
            use_container_width=True,
        )


def render_navigation_footer(
    prev_title: Optional[str] = None,
    prev_page: Optional[Any] = None,
    next_title: Optional[str] = None,
    next_page: Optional[Any] = None,
    export_page: Optional[Any] = None,
) -> None:
    """Render a clean, minimal footer allowing user to navigate between pages."""
    st.markdown('<div class="page-nav-footer">', unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1.2, 1, 1.2])

    with c1:
        if prev_title and prev_page:
            if st.button(f"&larr; Previous: {prev_title}", key=f"nav_prev_{prev_title}", use_container_width=True):
                st.switch_page(prev_page)

    with c2:
        if export_page:
            if st.button("Open Data Export Center", key=f"nav_exp_{prev_title}_{next_title}", use_container_width=True):
                st.switch_page(export_page)

    with c3:
        if next_title and next_page:
            if st.button(f"Next: {next_title} &rarr;", key=f"nav_next_{next_title}", use_container_width=True):
                st.switch_page(next_page)

    st.markdown("</div>", unsafe_allow_html=True)
