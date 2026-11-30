"""
View: Pipeline & Data Quality Verification.
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from styles import (
    render_insight_box,
    render_kpi_card,
    render_pipeline_diagram,
    render_section_header,
)
from views.common import (
    get_dataset_bundle,
    render_navigation_footer,
    render_view_header,
)


def render_pipeline_page(prev_page=None, next_page=None, export_page=None) -> None:
    bundle = get_dataset_bundle()
    render_view_header(bundle)

    st.markdown(
        render_section_header(
            eyebrow="System & Data Verification",
            title="Big Data Pipeline & Data Quality Audit",
            description="End-to-end distributed processing pipeline, file audit trail, and cross-dataset reconciliation.",
        ),
        unsafe_allow_html=True,
    )

    # Pipeline Diagram
    st.markdown('<div class="sidebar-section-title">End-to-End Distributed Architecture</div>', unsafe_allow_html=True)
    st.markdown(render_pipeline_diagram(), unsafe_allow_html=True)

    st.markdown(
        render_insight_box(
            title="System Architecture Clarification",
            content=(
                "The Streamlit dashboard operates on aggregated analytics exported from Apache Hive tables into TSV format. "
                "The 120,534 raw JSON records were ingested into Hadoop HDFS, preprocessed with Apache Spark into columnar Parquet partitions, "
                "and aggregated with Hive SQL. The dashboard reads the resulting exported analytical tables rather than issuing live interactive queries to HDFS."
            ),
        ),
        unsafe_allow_html=True,
    )

    # Reconciliation KPIs
    col1, col2, col3 = st.columns(3)
    events_sum = bundle.df_events["total_events"].sum() if not bundle.df_events.empty else 0
    hourly_sum = bundle.df_hourly["total_events"].sum() if not bundle.df_hourly.empty else 0
    reconciliation_match = (events_sum == hourly_sum) and (events_sum > 0)

    with col1:
        st.markdown(
            render_kpi_card(
                label="Event Dist. Total",
                value=f"{events_sum:,}",
                subtext="Calculated from event_distribution.tsv",
            ),
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            render_kpi_card(
                label="Hourly Activity Total",
                value=f"{hourly_sum:,}",
                subtext="Calculated from hourly_activity.tsv",
            ),
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            render_kpi_card(
                label="Cross-Dataset Reconciliation",
                value="100% Match" if reconciliation_match else "Mismatch Detected",
                subtext=f"Exact match ({bundle.total_events_calculated:,} total events)",
            ),
            unsafe_allow_html=True,
        )

    # Audit Table
    st.markdown('<div class="sidebar-section-title">Source File Validation Status & Metadata Audit</div>', unsafe_allow_html=True)

    audit_rows = []
    for key, meta in bundle.metadata.items():
        audit_rows.append({
            "Dataset Key": key,
            "Filename": meta.filename,
            "File Exists": "Yes" if meta.exists else "No",
            "File Size (Bytes)": f"{meta.file_size_bytes:,}",
            "Rows Loaded": meta.row_count,
            "Expected Rows": meta.expected_rows,
            "Missing Values": meta.missing_values_count,
            "Last Modified (UTC)": meta.last_modified_utc or "N/A",
            "Validation Status": "Pass" if meta.is_valid else "Warning",
        })

    audit_df = pd.DataFrame(audit_rows)

    st.dataframe(
        audit_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Dataset Key": st.column_config.TextColumn("Dataset Key"),
            "Filename": st.column_config.TextColumn("Filename"),
            "File Exists": st.column_config.TextColumn("File Exists"),
            "File Size (Bytes)": st.column_config.TextColumn("File Size (Bytes)"),
            "Rows Loaded": st.column_config.NumberColumn("Rows Loaded", format="%d"),
            "Expected Rows": st.column_config.NumberColumn("Expected Rows", format="%d"),
            "Missing Values": st.column_config.NumberColumn("Missing Values", format="%d"),
            "Last Modified (UTC)": st.column_config.TextColumn("Last Modified (UTC)"),
            "Validation Status": st.column_config.TextColumn("Validation Status"),
        },
    )

    # Navigation footer
    render_navigation_footer(
        prev_title="Event Action Comparison",
        prev_page=prev_page,
        next_title="Data Export Center",
        next_page=next_page,
        export_page=export_page,
    )
