"""
View: GitHub Actor Comparison.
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


def render_actor_page(prev_page=None, next_page=None, export_page=None) -> None:
    bundle = get_dataset_bundle()
    render_view_header(bundle)

    st.markdown(
        render_section_header(
            eyebrow="Comparative Analytics | Dimension 05",
            title="GitHub Actor & Account Comparison",
            description="Activity comparison of top 10 accounts with automated service account classification.",
        ),
        unsafe_allow_html=True,
    )

    df_actors = bundle.df_actors.copy()
    if df_actors.empty:
        st.info("GitHub actor dataset unavailable.")
        return

    top_actor = df_actors.iloc[0]
    total_actor_events = df_actors["total_events"].sum()
    share_of_all_events = (total_actor_events / bundle.total_events_calculated) * 100

    col_kpi1, col_kpi2, col_kpi3 = st.columns(3)
    with col_kpi1:
        st.markdown(
            render_kpi_card(
                label="Primary Active Account",
                value=f"{top_actor['total_events']:,}",
                subtext=f"{top_actor['actor_login']} (53.6% of top-10 volume)",
            ),
            unsafe_allow_html=True,
        )
    with col_kpi2:
        st.markdown(
            render_kpi_card(
                label="Top 10 Cumulative Events",
                value=f"{total_actor_events:,}",
                subtext=f"{share_of_all_events:.2f}% of all {bundle.total_events_calculated:,} platform events",
            ),
            unsafe_allow_html=True,
        )
    with col_kpi3:
        bot_count = sum(1 for a in df_actors["actor_login"] if "[bot]" in str(a).lower())
        st.markdown(
            render_kpi_card(
                label="Automated Service Accounts",
                value=f"{bot_count} of 10",
                subtext="Accounts carrying explicit '[bot]' suffix",
            ),
            unsafe_allow_html=True,
        )

    st.markdown(
        render_insight_box(
            title="Account Classification & Bot Identification Methodology",
            content=(
                "In GitHub event streams, accounts with explicit <code>[bot]</code> naming suffixes "
                "(such as <code>github-actions[bot]</code>, <code>dependabot[bot]</code>, and <code>coderabbitai[bot]</code>) "
                "represent automated integration services rather than individual human contributors. "
                "The primary actor (<code>github-actions[bot]</code>) single-handedly generated 13,313 events, "
                "illustrating that automated CI/CD runners represent the most prolific category of platform actors."
            ),
        ),
        unsafe_allow_html=True,
    )

    col_chart, col_table = st.columns([1.1, 0.9])

    with col_chart:
        fig_actors = charts.create_top_actors_bar(df_actors)
        st.plotly_chart(fig_actors, use_container_width=True)

    with col_table:
        st.markdown('<div class="sidebar-section-title">Top 10 GitHub Actors / Accounts Comparison</div>', unsafe_allow_html=True)
        table_df = df_actors.copy()
        table_df.insert(0, "rank", range(1, len(table_df) + 1))
        table_df["account_type"] = table_df["actor_login"].apply(
            lambda name: "Automated Bot ([bot])" if "[bot]" in str(name).lower() else "Standard / Integration Account"
        )
        table_df["share_pct"] = (table_df["total_events"] / total_actor_events) * 100
        table_df.columns = ["Rank", "Account Login", "Total Events", "Account Type", "Share of Top 10 (%)"]

        st.dataframe(
            table_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Rank": st.column_config.NumberColumn("Rank", format="%d"),
                "Account Login": st.column_config.TextColumn("Account Login"),
                "Total Events": st.column_config.NumberColumn("Total Events", format="%,d"),
                "Account Type": st.column_config.TextColumn("Account Type"),
                "Share of Top 10 (%)": st.column_config.NumberColumn("Share of Top 10 (%)", format="%.2f%%"),
            },
        )

    # Quick export widget for this comparison
    render_quick_export(df_actors, "github_top_actors", title="Quick Export: Top Actors Dataset")

    # Navigation footer
    render_navigation_footer(
        prev_title="Repository Comparison",
        prev_page=prev_page,
        next_title="Event Action Comparison",
        next_page=next_page,
        export_page=export_page,
    )
