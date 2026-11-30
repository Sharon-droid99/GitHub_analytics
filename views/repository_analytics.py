"""
View: Repository Activity Comparison.
"""

from __future__ import annotations

import streamlit as st

import charts
from styles import render_insight_box, render_kpi_card, render_section_header
from views.common import (
    get_dataset_bundle,
    render_navigation_footer,
    render_quick_export,
    render_view_header,
)


def render_repository_page(prev_page=None, next_page=None, export_page=None) -> None:
    bundle = get_dataset_bundle()
    render_view_header(bundle)

    st.markdown(
        render_section_header(
            eyebrow="Comparative Analytics | Dimension 04",
            title="Repository Activity Comparison",
            description="Ranking and relative contribution of the top 15 repositories captured in the Hive export.",
        ),
        unsafe_allow_html=True,
    )

    df_repos = bundle.df_repos.copy()
    if df_repos.empty:
        st.info("Repository analytics dataset unavailable.")
        return

    top_repo = df_repos.iloc[0]
    total_repo_events = df_repos["total_events"].sum()
    mean_events = df_repos["total_events"].mean()

    # 3 Comparative KPI Cards
    col_kpi1, col_kpi2, col_kpi3 = st.columns(3)
    with col_kpi1:
        st.markdown(
            render_kpi_card(
                label="Primary Repository",
                value=f"{top_repo['total_events']:,}",
                subtext=top_repo["repo_name"],
            ),
            unsafe_allow_html=True,
        )
    with col_kpi2:
        st.markdown(
            render_kpi_card(
                label="Top 15 Combined Volume",
                value=f"{total_repo_events:,}",
                subtext="Total events logged across top 15 repositories",
            ),
            unsafe_allow_html=True,
        )
    with col_kpi3:
        st.markdown(
            render_kpi_card(
                label="Top 15 Benchmark Mean",
                value=f"{mean_events:.1f}",
                subtext="Average events per top-15 repository",
            ),
            unsafe_allow_html=True,
        )

    st.markdown(
        render_insight_box(
            title="Scope & Methodology Note",
            content=(
                "These figures represent the 15 most active repositories within the collected 120,534 event records "
                "on 25 November 2026. They do not constitute platform-wide repository rankings across all of GitHub."
            ),
        ),
        unsafe_allow_html=True,
    )

    # Search filter
    search_query = st.text_input(
        "Search Repository Name or Organization:",
        value="",
        placeholder="Type repository name, e.g. CodePulse, docker, riemann...",
    )

    filtered_repos = df_repos.copy()
    if search_query:
        filtered_repos = filtered_repos[
            filtered_repos["repo_name"].str.contains(search_query, case=False, na=False)
        ]

    # Chart & Table
    col_chart, col_table = st.columns([1.1, 0.9])

    with col_chart:
        fig_repos = charts.create_top_repositories_bar(filtered_repos)
        st.plotly_chart(fig_repos, use_container_width=True)

    with col_table:
        st.markdown('<div class="sidebar-section-title">Repository Activity Ranking Table</div>', unsafe_allow_html=True)
        table_df = filtered_repos.copy()
        table_df.insert(0, "rank", range(1, len(table_df) + 1))
        table_df["share_of_top15"] = (table_df["total_events"] / total_repo_events) * 100
        table_df.columns = ["Rank", "Repository Name", "Total Events", "Share of Top 15 (%)"]

        st.dataframe(
            table_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Rank": st.column_config.NumberColumn("Rank", format="%d"),
                "Repository Name": st.column_config.TextColumn("Repository Name"),
                "Total Events": st.column_config.NumberColumn("Total Events", format="%,d"),
                "Share of Top 15 (%)": st.column_config.NumberColumn("Share of Top 15 (%)", format="%.2f%%"),
            },
        )

    # Quick export widget for this comparison
    render_quick_export(df_repos, "github_top_repositories", title="Quick Export: Top Repositories Dataset")

    # Navigation footer
    render_navigation_footer(
        prev_title="Temporal Activity",
        prev_page=prev_page,
        next_title="GitHub Actor Comparison",
        next_page=next_page,
        export_page=export_page,
    )
