"""
View: Event Action Comparison.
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


def render_action_page(prev_page=None, next_page=None, export_page=None) -> None:
    bundle = get_dataset_bundle()
    render_view_header(bundle)

    st.markdown(
        render_section_header(
            eyebrow="Comparative Analytics | Dimension 06",
            title="Event Action & Payload Comparison",
            description="Comparative analysis of the 20 most frequent event-action combinations.",
        ),
        unsafe_allow_html=True,
    )

    df_actions = bundle.df_actions.copy()
    if df_actions.empty:
        st.info("Event action dataset unavailable.")
        return

    # Multiselect filter by parent event category
    available_parent_types = sorted(df_actions["event_type"].unique().tolist())
    selected_parent_types = st.multiselect(
        "Filter by Parent Event Category:",
        options=available_parent_types,
        default=[],
        help="Filter combinations by parent event category. Leave empty to compare all top 20 combinations.",
    )

    active_selection = selected_parent_types if selected_parent_types else None

    filtered_actions = df_actions.copy()
    if active_selection:
        filtered_actions = filtered_actions[filtered_actions["event_type"].isin(active_selection)]

    total_action_events = df_actions["total_events"].sum()
    top_combo = df_actions.iloc[0]

    col_kpi1, col_kpi2, col_kpi3 = st.columns(3)
    with col_kpi1:
        st.markdown(
            render_kpi_card(
                label="Primary Event-Action",
                value=f"{top_combo['total_events']:,}",
                subtext=f"{top_combo['event_type']} ({top_combo['action']})",
            ),
            unsafe_allow_html=True,
        )
    with col_kpi2:
        st.markdown(
            render_kpi_card(
                label="PR Action Breakdown",
                value="opened + merged",
                subtext="14,416 opened vs 12,462 merged PRs",
            ),
            unsafe_allow_html=True,
        )
    with col_kpi3:
        st.markdown(
            render_kpi_card(
                label="Top 20 Captured Volume",
                value=f"{total_action_events:,}",
                subtext=f"{(total_action_events / bundle.total_events_calculated) * 100:.2f}% of all platform events",
            ),
            unsafe_allow_html=True,
        )

    st.markdown(
        render_insight_box(
            title="Payload Semantics & Schema Behavior",
            content=(
                "Certain GitHub event schemas (such as <code>PushEvent</code>, <code>CreateEvent</code>, and <code>DeleteEvent</code>) "
                "do not contain an <code>action</code> subfield in their API payload. The string <code>Not Available</code> "
                "is an authentic representation of these schema types and is preserved as a valid analytical category."
            ),
        ),
        unsafe_allow_html=True,
    )

    col_chart, col_table = st.columns([1.1, 0.9])

    with col_chart:
        fig_actions = charts.create_top_actions_bar(filtered_actions)
        st.plotly_chart(fig_actions, use_container_width=True)

    with col_table:
        st.markdown('<div class="sidebar-section-title">Event-Action Combinations Breakdown</div>', unsafe_allow_html=True)
        table_df = filtered_actions.copy()
        table_df.insert(0, "rank", range(1, len(table_df) + 1))
        table_df["share_pct"] = (table_df["total_events"] / total_action_events) * 100

        display_df = table_df[["rank", "event_type", "action", "total_events", "share_pct"]].copy()
        display_df.columns = ["Rank", "Event Category", "Action", "Total Events", "Share of Top Actions (%)"]

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Rank": st.column_config.NumberColumn("Rank", format="%d"),
                "Event Category": st.column_config.TextColumn("Event Category"),
                "Action": st.column_config.TextColumn("Action"),
                "Total Events": st.column_config.NumberColumn("Total Events", format="%,d"),
                "Share of Top Actions (%)": st.column_config.NumberColumn("Share of Top Actions (%)", format="%.2f%%"),
            },
        )

    # Quick export widget for this comparison
    render_quick_export(
        df_actions[["event_type", "action", "total_events"]],
        "github_top_actions",
        title="Quick Export: Top Event-Actions Dataset",
    )

    # Navigation footer
    render_navigation_footer(
        prev_title="GitHub Actor Comparison",
        prev_page=prev_page,
        next_title="Pipeline & Data Quality",
        next_page=next_page,
        export_page=export_page,
    )
