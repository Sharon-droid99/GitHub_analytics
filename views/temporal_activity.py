"""
View: Temporal Activity Comparison.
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


def render_temporal_activity_page(prev_page=None, next_page=None, export_page=None) -> None:
    bundle = get_dataset_bundle()
    render_view_header(bundle)

    st.markdown(
        render_section_header(
            eyebrow="Comparative Analytics | Dimension 03",
            title="Temporal Activity Comparison (24 UTC Hours)",
            description="Hourly diurnal patterns, peak-to-trough dynamics, and deviation benchmarks.",
        ),
        unsafe_allow_html=True,
    )

    df_hourly = bundle.df_hourly.copy()
    if df_hourly.empty:
        st.info("Hourly activity dataset unavailable.")
        return

    total_events = bundle.total_events_calculated
    peak_row = df_hourly.loc[df_hourly["total_events"].idxmax()]
    low_row = df_hourly.loc[df_hourly["total_events"].idxmin()]
    mean_hourly = df_hourly["total_events"].mean()

    # 4 Comparative KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(
            render_kpi_card(
                label="Peak Hour",
                value=f"{peak_row['event_hour']}:00 UTC",
                subtext=f"{peak_row['total_events']:,} events ({(peak_row['total_events'] / total_events) * 100:.2f}%)",
            ),
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            render_kpi_card(
                label="Lowest Hour",
                value=f"{low_row['event_hour']}:00 UTC",
                subtext=f"{low_row['total_events']:,} events ({(low_row['total_events'] / total_events) * 100:.2f}%)",
            ),
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            render_kpi_card(
                label="Hourly Benchmark Mean",
                value=f"{mean_hourly:,.0f}",
                subtext="Events per hour daily baseline",
            ),
            unsafe_allow_html=True,
        )
    with col4:
        ratio = peak_row["total_events"] / low_row["total_events"]
        st.markdown(
            render_kpi_card(
                label="Peak-to-Trough Dynamic",
                value=f"{ratio:.2f}x",
                subtext=f"Surge amplitude ({peak_row['total_events'] - low_row['total_events']:,} delta)",
            ),
            unsafe_allow_html=True,
        )

    # Line Chart and Bar Chart
    col_line, col_bar = st.columns(2)
    with col_line:
        fig_line = charts.create_hourly_activity_line(df_hourly)
        st.plotly_chart(fig_line, use_container_width=True)

    with col_bar:
        fig_bar = charts.create_hourly_activity_bar(df_hourly)
        st.plotly_chart(fig_bar, use_container_width=True)

    # Temporal Insight Box
    st.markdown(
        render_insight_box(
            title="Temporal Dynamics & Global Timezone Overlap",
            content=(
                "Hourly activity follows a consistent baseline averaging 3,500 to 4,500 events per hour during European "
                "working hours (08:00 to 16:00 UTC). A pronounced surge commences at 20:00 UTC, reaching an apex at "
                "<strong>21:00 UTC (16,749 events)</strong> followed by a secondary surge at <strong>23:00 UTC (13,887 events)</strong>. "
                "This surge correlates with end-of-day automated CI test runs and commit pushes across North American engineering hubs."
            ),
        ),
        unsafe_allow_html=True,
    )

    # Detailed Comparative Hourly Table
    st.markdown('<div class="sidebar-section-title">Hourly Activity Records & Deviations from Daily Mean</div>', unsafe_allow_html=True)
    table_df = df_hourly[["event_hour", "total_events"]].copy()
    table_df["share_pct"] = (table_df["total_events"] / total_events) * 100
    table_df["deviation_from_mean"] = table_df["total_events"] - mean_hourly
    table_df["formatted_hour"] = table_df["event_hour"].apply(lambda h: f"{h}:00 UTC")

    display_df = table_df[["formatted_hour", "total_events", "share_pct", "deviation_from_mean"]].copy()
    display_df.columns = ["Hour (UTC)", "Total Events", "Share of Daily Volume (%)", "Deviation from Mean"]

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Hour (UTC)": st.column_config.TextColumn("Hour (UTC)"),
            "Total Events": st.column_config.NumberColumn("Total Events", format="%,d"),
            "Share of Daily Volume (%)": st.column_config.NumberColumn("Share of Daily Volume (%)", format="%.2f%%"),
            "Deviation from Mean": st.column_config.NumberColumn("Deviation from Mean", format="%+,d"),
        },
    )

    # Quick export widget for this comparison
    render_quick_export(
        df_hourly[["event_hour", "total_events"]],
        "github_hourly_activity",
        title="Quick Export: Hourly Activity Dataset",
    )

    # Navigation footer
    render_navigation_footer(
        prev_title="Event Distribution",
        prev_page=prev_page,
        next_title="Repository Comparison",
        next_page=next_page,
        export_page=export_page,
    )
