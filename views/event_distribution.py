"""
View: Event Distribution Comparison.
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


def render_event_distribution_page(prev_page=None, next_page=None, export_page=None) -> None:
    bundle = get_dataset_bundle()
    render_view_header(bundle)

    st.markdown(
        render_section_header(
            eyebrow="Comparative Analytics | Dimension 02",
            title="Event Distribution Comparison",
            description="Comparative analysis across all 16 observed GitHub interaction categories.",
        ),
        unsafe_allow_html=True,
    )

    df_events = bundle.df_events.copy()
    if df_events.empty:
        st.info("Event distribution dataset unavailable.")
        return

    # Multiselect filter for focused comparison
    all_events = df_events["event_type"].tolist()
    selected_events = st.multiselect(
        "Focus on Specific Event Categories:",
        options=all_events,
        default=[],
        help="Select one or more categories to filter comparisons. Leave empty to compare all 16 event categories.",
    )

    active_selection = selected_events if selected_events else None

    # Comparative KPIs
    col1, col2, col3 = st.columns(3)
    pr_events = df_events[df_events["event_type"] == "PullRequestEvent"]["total_events"].iloc[0]
    push_events = df_events[df_events["event_type"] == "PushEvent"]["total_events"].iloc[0]
    pr_ratio = pr_events / push_events

    with col1:
        st.markdown(
            render_kpi_card(
                label="Dominant Category",
                value="PullRequestEvent",
                subtext=f"{pr_events:,} events (28.85% of platform activity)",
            ),
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            render_kpi_card(
                label="PullRequest to Push Ratio",
                value=f"{pr_ratio:.2f}x",
                subtext=f"Pull requests exceed pushes by {(pr_ratio - 1) * 100:.1f}%",
            ),
            unsafe_allow_html=True,
        )

    with col3:
        top_3_pct = df_events.iloc[:3]["percentage"].sum()
        st.markdown(
            render_kpi_card(
                label="Top 3 Concentration",
                value=f"{top_3_pct:.2f}%",
                subtext="PR, Push, and IssueComment combined share",
            ),
            unsafe_allow_html=True,
        )

    # Charts: Bar and Donut side-by-side
    col_bar, col_donut = st.columns([1.1, 0.9])

    with col_bar:
        fig_bar = charts.create_event_distribution_bar(df_events, active_selection)
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_donut:
        fig_donut = charts.create_event_distribution_donut(df_events, active_selection)
        st.plotly_chart(fig_donut, use_container_width=True)

    # Comparative Observation Box
    st.markdown(
        render_insight_box(
            title="Empirical Observation: Collaborative vs Direct Contributions",
            content=(
                "Analysis of category distributions demonstrates that contemporary GitHub software development is "
                "heavily oriented toward structured code review. <code>PullRequestEvent</code> (34,772 events; 28.85%) "
                "exceeds direct <code>PushEvent</code> contributions (23,889 events; 19.82%) by a factor of 1.46x. "
                "Combined with <code>IssueCommentEvent</code> (20,012 events; 16.60%) and <code>IssuesEvent</code> (14,087 events; 11.69%), "
                "collaborative governance accounts for more than 76% of total platform traffic."
            ),
        ),
        unsafe_allow_html=True,
    )

    # Detailed Comparison Table
    st.markdown('<div class="sidebar-section-title">Complete Category Comparison Table</div>', unsafe_allow_html=True)
    table_df = df_events.copy()
    if active_selection:
        table_df = table_df[table_df["event_type"].isin(active_selection)]

    table_df.insert(0, "rank", range(1, len(table_df) + 1))
    table_df.columns = ["Rank", "Event Category", "Total Events", "Percentage Share (%)"]

    st.dataframe(
        table_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Rank": st.column_config.NumberColumn("Rank", format="%d"),
            "Event Category": st.column_config.TextColumn("Event Category"),
            "Total Events": st.column_config.NumberColumn("Total Events", format="%,d"),
            "Percentage Share (%)": st.column_config.ProgressColumn(
                "Percentage Share (%)",
                format="%.2f%%",
                min_value=0.0,
                max_value=100.0,
            ),
        },
    )

    # Quick export widget for this comparison
    render_quick_export(df_events, "github_event_distribution", title="Quick Export: Event Distribution Dataset")

    # Navigation footer
    render_navigation_footer(
        prev_title="Executive Overview",
        prev_page=prev_page,
        next_title="Temporal Activity",
        next_page=next_page,
        export_page=export_page,
    )
