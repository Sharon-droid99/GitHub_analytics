"""
View: Examiner Project Briefing.
"""

from __future__ import annotations

import streamlit as st

from styles import render_section_header
from views.common import (
    get_dataset_bundle,
    render_navigation_footer,
    render_view_header,
)


def render_briefing_page(prev_page=None, export_page=None) -> None:
    bundle = get_dataset_bundle()
    render_view_header(bundle)

    st.markdown(
        render_section_header(
            eyebrow="Academic Defense Reference",
            title="Examiner Project Briefing & Technical Methodology",
            description="Comprehensive technical defense documentation designed for MSc Data Science evaluation.",
        ),
        unsafe_allow_html=True,
    )

    with st.expander("1. What GH Archive Data Represents", expanded=True):
        st.markdown(
            """
            **GH Archive** is an open-source archive project that continuously monitors and records the public GitHub timeline. 
            It captures every public interaction on GitHub—ranging from code pushes and pull requests to issue comments, 
            releases, and repository stars—in JSON format.
            
            Because the archive captures every interaction event in real time across millions of repositories worldwide, 
            it constitutes a high-velocity, semi-structured Big Data stream ideal for studying global software engineering 
            dynamics, collaborative workflows, and automated continuous integration practices.
            """
        )

    with st.expander("2. Problem Statement & Research Motivation", expanded=True):
        st.markdown(
            """
            Modern software engineering is decentralized and heavily reliant on automation. However, analysing 
            developer interactions across global open-source ecosystems introduces significant Big Data challenges:
            
            - **High Velocity and Volume:** Processing hundreds of thousands of nested JSON events per day requires scalable infrastructure.
            - **Heterogeneous Event Schemas:** Events vary widely in structure (e.g., `PushEvent` contains commit arrays, while `PullRequestEvent` contains nested PR metadata).
            - **Action Semantics:** Differentiating between human developer contributions and automated bot activity (CI/CD pipelines, dependency scanners) is critical for authentic developer productivity analysis.
            
            This project provides an end-to-end Big Data analytics pipeline to ingest, clean, partition, aggregate, and visualize global GitHub developer activity.
            """
        )

    with st.expander("3. Why Hadoop, Spark, and Hive Were Used", expanded=True):
        st.markdown(
            """
            - **Apache Hadoop (HDFS):** Provides fault-tolerant, horizontally scalable distributed storage for raw, semi-structured GH Archive JSON dumps.
            - **Apache Spark:** Delivers distributed in-memory compute for extracting, parsing, and projecting nested JSON events into structured columnar Parquet format.
            - **Apache Hive:** Facilitates schema-on-read SQL aggregations, external table definitions, and analytical queries over Parquet data stored in HDFS.
            - **Streamlit & Plotly:** Delivers a lightweight, interactive, and reproducible analytical presentation tier that renders the Hive export results with enterprise visual rigor.
            """
        )

    with st.expander("4. End-to-End Processing Workflow", expanded=True):
        st.markdown(
            """
            1. **Ingestion:** Raw compressed JSON event streams from GH Archive were downloaded and placed into Hadoop HDFS.
            2. **Spark ETL:** An Apache Spark job loaded the raw JSON files, inferred schema structures, flattened nested payload columns, and wrote out partitioned Parquet datasets.
            3. **Hive External Tables:** External tables were defined in Apache Hive pointing to the Parquet files in HDFS.
            4. **SQL Analytics:** Analytical queries were executed in Hive to compute event distributions, hourly temporal trends, repository rankings, actor volumes, and event-action combinations.
            5. **Export & Visualization:** Query results were exported as tab-separated values (TSV) through a shared folder into the Windows host environment, where this Streamlit dashboard loads, validates, and renders them interactively.
            """
        )

    with st.expander("5. Key Findings & Empirical Insights", expanded=True):
        st.markdown(
            """
            - **Collaboration Dominates Solo Pushes:** `PullRequestEvent` (28.85%) significantly exceeds `PushEvent` (19.82%), demonstrating that open-source development is primarily governed by peer-reviewed pull request workflows rather than unreviewed direct commits.
            - **Automation Outpaces Human Volume:** The single most active account (`github-actions[bot]`) logged 13,313 events—more than 53% of all top-10 actor activity—highlighting the critical role of automated continuous integration in modern software ecosystems.
            - **Diurnal Surge:** Platform activity exhibits a distinct peak in late UTC hours (21:00 UTC at 16,749 events and 23:00 UTC at 13,887 events), reflecting concurrent working hours across European and North American software development centers.
            """
        )

    # Navigation footer
    render_navigation_footer(
        prev_title="Data Export Center",
        prev_page=export_page,
        next_title=None,
        next_page=None,
        export_page=export_page,
    )
