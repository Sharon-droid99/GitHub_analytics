"""
Plotly Chart Builders for GitHub Developer Activity Analytics.

All charts adhere to the minimalist, research-oriented design specifications:
monochromatic slate/navy palette, clean typography, refined hover templates,
and zero decorative emojis or saturated gradients.
"""

from __future__ import annotations

import copy
from typing import Any, Dict, List, Optional

import pandas as pd
import plotly.graph_objects as go

from styles import (
    COLOR_PRIMARY_NAVY,
    COLOR_SECONDARY_SLATE,
    COLOR_MUTED_GREY,
    COLOR_BORDER_LIGHT,
    COLOR_TEXT_CHARCOAL,
    COLOR_ACCENT_HOVER,
    PALETTE_MONOCHROME_SERIES,
)


def get_base_layout() -> Dict[str, Any]:
    """Return a fresh copy of the base layout configuration."""
    return dict(
        font=dict(
            family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif",
            color=COLOR_TEXT_CHARCOAL,
            size=12,
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=40, b=20),
        hoverlabel=dict(
            bgcolor="#ffffff",
            bordercolor=COLOR_BORDER_LIGHT,
            font=dict(color=COLOR_TEXT_CHARCOAL, size=12),
        ),
        xaxis=dict(
            showgrid=True,
            gridcolor="#f1f5f9",
            gridwidth=1,
            zeroline=False,
            linecolor=COLOR_BORDER_LIGHT,
            tickfont=dict(color=COLOR_SECONDARY_SLATE, size=11),
            title_font=dict(color=COLOR_TEXT_CHARCOAL, size=12),
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#f1f5f9",
            gridwidth=1,
            zeroline=False,
            linecolor=COLOR_BORDER_LIGHT,
            tickfont=dict(color=COLOR_SECONDARY_SLATE, size=11),
            title_font=dict(color=COLOR_TEXT_CHARCOAL, size=12),
        ),
    )


def apply_custom_layout(
    fig: go.Figure,
    title_text: str,
    height: int = 400,
    xaxis_title: Optional[str] = None,
    yaxis_title: Optional[str] = None,
    xaxis_range: Optional[List[float]] = None,
    xaxis_tickangle: Optional[int] = None,
    showlegend: bool = False,
    legend_dict: Optional[Dict[str, Any]] = None,
) -> go.Figure:
    """Safely apply design system theme to a Plotly figure."""
    layout = get_base_layout()
    layout["title"] = dict(
        text=title_text,
        font=dict(size=14, color=COLOR_TEXT_CHARCOAL),
        x=0.0,
        y=0.98,
    )
    layout["height"] = height
    layout["showlegend"] = showlegend

    if xaxis_title:
        layout["xaxis"]["title"] = xaxis_title
    if yaxis_title:
        layout["yaxis"]["title"] = yaxis_title
    if xaxis_range:
        layout["xaxis"]["range"] = xaxis_range
    if xaxis_tickangle is not None:
        layout["xaxis"]["tickangle"] = xaxis_tickangle
    if legend_dict:
        layout["legend"] = legend_dict

    fig.update_layout(**layout)
    return fig


def create_event_distribution_bar(
    df: pd.DataFrame,
    selected_events: Optional[List[str]] = None,
) -> go.Figure:
    """
    Generate horizontal bar chart for GitHub event category distribution.
    Bars sorted descending by total event count.
    """
    plot_df = df.copy()
    if selected_events:
        plot_df = plot_df[plot_df["event_type"].isin(selected_events)]

    # Sort ascending for horizontal bar (Plotly draws bottom-up)
    plot_df = plot_df.sort_values(by="total_events", ascending=True)

    fig = go.Figure(
        data=[
            go.Bar(
                x=plot_df["total_events"],
                y=plot_df["event_type"],
                orientation="h",
                marker=dict(
                    color=COLOR_PRIMARY_NAVY,
                    line=dict(color=COLOR_ACCENT_HOVER, width=1),
                ),
                text=plot_df.apply(
                    lambda r: f"{r['total_events']:,} ({r['percentage']:.2f}%)", axis=1
                ),
                textposition="outside",
                textfont=dict(color=COLOR_SECONDARY_SLATE, size=11),
                hovertemplate=(
                    "<b>%{y}</b><br>"
                    "Total Events: %{x:,}<br>"
                    "<extra></extra>"
                ),
            )
        ]
    )

    max_val = plot_df["total_events"].max() if not plot_df.empty else 100
    x_range = [0, max_val * 1.24]

    apply_custom_layout(
        fig=fig,
        title_text="Event Count by Category",
        height=max(420, len(plot_df) * 26),
        xaxis_title="Number of Events",
        yaxis_title="Event Category",
        xaxis_range=x_range,
    )
    return fig


def create_event_distribution_donut(
    df: pd.DataFrame,
    selected_events: Optional[List[str]] = None,
) -> go.Figure:
    """
    Generate a clean donut chart showing proportion of event types.
    Uses sequential monochromatic palette for visual consistency.
    """
    plot_df = df.copy()
    if selected_events:
        plot_df = plot_df[plot_df["event_type"].isin(selected_events)]

    plot_df = plot_df.sort_values(by="total_events", ascending=False)

    colors = PALETTE_MONOCHROME_SERIES[: len(plot_df)]
    if len(colors) < len(plot_df):
        colors = (PALETTE_MONOCHROME_SERIES * ((len(plot_df) // len(PALETTE_MONOCHROME_SERIES)) + 1))[
            : len(plot_df)
        ]

    fig = go.Figure(
        data=[
            go.Pie(
                labels=plot_df["event_type"],
                values=plot_df["total_events"],
                hole=0.55,
                marker=dict(
                    colors=colors,
                    line=dict(color="#ffffff", width=1.5),
                ),
                textinfo="percent",
                textposition="inside",
                insidetextorientation="radial",
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "Events: %{value:,}<br>"
                    "Share: %{percent}<br>"
                    "<extra></extra>"
                ),
            )
        ]
    )

    apply_custom_layout(
        fig=fig,
        title_text="Category Proportion Distribution",
        height=420,
        showlegend=True,
        legend_dict=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.02,
            font=dict(size=11, color=COLOR_SECONDARY_SLATE),
        ),
    )
    return fig


def create_hourly_activity_line(df: pd.DataFrame) -> go.Figure:
    """
    Generate interactive line chart showing hourly activity across 24 UTC hours.
    Includes average hourly volume reference line.
    """
    plot_df = df.sort_values(by="event_hour").copy()
    avg_events = plot_df["total_events"].mean()

    fig = go.Figure()

    # Average reference line
    fig.add_trace(
        go.Scatter(
            x=plot_df["hour_label"],
            y=[avg_events] * len(plot_df),
            mode="lines",
            name="Daily Mean",
            line=dict(color=COLOR_MUTED_GREY, width=1.5, dash="dot"),
            hovertemplate=f"Mean: {avg_events:,.0f} events/hr<extra></extra>",
        )
    )

    # Main hourly activity line
    fig.add_trace(
        go.Scatter(
            x=plot_df["hour_label"],
            y=plot_df["total_events"],
            mode="lines+markers",
            name="Events Volume",
            line=dict(color=COLOR_PRIMARY_NAVY, width=2.5),
            marker=dict(size=6, color=COLOR_PRIMARY_NAVY, line=dict(color="#ffffff", width=1.5)),
            fill="tozeroy",
            fillcolor="rgba(30, 58, 95, 0.06)",
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Events: %{y:,}<br>"
                "<extra></extra>"
            ),
        )
    )

    apply_custom_layout(
        fig=fig,
        title_text="24-Hour Temporal Event Volume (UTC)",
        height=380,
        xaxis_title="Hour (UTC)",
        yaxis_title="Total Events",
        xaxis_tickangle=-45,
        showlegend=True,
        legend_dict=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1.0,
            font=dict(size=11, color=COLOR_SECONDARY_SLATE),
        ),
    )
    return fig


def create_hourly_activity_bar(df: pd.DataFrame) -> go.Figure:
    """
    Generate hourly bar chart with peak hour distinguished.
    """
    plot_df = df.sort_values(by="event_hour").copy()
    max_val = plot_df["total_events"].max()

    colors = [
        COLOR_PRIMARY_NAVY if val == max_val else "#64748b"
        for val in plot_df["total_events"]
    ]

    fig = go.Figure(
        data=[
            go.Bar(
                x=plot_df["hour_label"],
                y=plot_df["total_events"],
                marker=dict(color=colors, line=dict(color=COLOR_BORDER_LIGHT, width=1)),
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Events: %{y:,}<br>"
                    "<extra></extra>"
                ),
            )
        ]
    )

    apply_custom_layout(
        fig=fig,
        title_text="Hourly Event Distribution",
        height=380,
        xaxis_title="Hour (UTC)",
        yaxis_title="Total Events",
        xaxis_tickangle=-45,
    )
    return fig


def create_top_repositories_bar(df: pd.DataFrame) -> go.Figure:
    """
    Generate horizontal ranking bar chart for the top 15 repositories.
    """
    plot_df = df.sort_values(by="total_events", ascending=True).copy()

    fig = go.Figure(
        data=[
            go.Bar(
                x=plot_df["total_events"],
                y=plot_df["repo_name"],
                orientation="h",
                marker=dict(
                    color=COLOR_PRIMARY_NAVY,
                    line=dict(color=COLOR_ACCENT_HOVER, width=1),
                ),
                text=plot_df["total_events"].apply(lambda v: f"{v:,}"),
                textposition="outside",
                textfont=dict(color=COLOR_SECONDARY_SLATE, size=11),
                hovertemplate=(
                    "<b>%{y}</b><br>"
                    "Events: %{x:,}<br>"
                    "<extra></extra>"
                ),
            )
        ]
    )

    max_events = plot_df["total_events"].max() if not plot_df.empty else 100
    x_range = [0, max_events * 1.18]

    apply_custom_layout(
        fig=fig,
        title_text="Top 15 Most Active Repositories (Hive Export)",
        height=480,
        xaxis_title="Observed Events",
        yaxis_title="Repository",
        xaxis_range=x_range,
    )
    return fig


def create_top_actors_bar(df: pd.DataFrame) -> go.Figure:
    """
    Generate horizontal bar chart for top 10 GitHub actors/accounts.
    Distinguishes automated accounts with clear monochrome shading.
    """
    plot_df = df.sort_values(by="total_events", ascending=True).copy()

    colors = [
        COLOR_PRIMARY_NAVY if "[bot]" in str(actor).lower() else "#475569"
        for actor in plot_df["actor_login"]
    ]

    fig = go.Figure(
        data=[
            go.Bar(
                x=plot_df["total_events"],
                y=plot_df["actor_login"],
                orientation="h",
                marker=dict(
                    color=colors,
                    line=dict(color=COLOR_BORDER_LIGHT, width=1),
                ),
                text=plot_df["total_events"].apply(lambda v: f"{v:,}"),
                textposition="outside",
                textfont=dict(color=COLOR_SECONDARY_SLATE, size=11),
                hovertemplate=(
                    "<b>%{y}</b><br>"
                    "Total Events: %{x:,}<br>"
                    "<extra></extra>"
                ),
            )
        ]
    )

    max_events = plot_df["total_events"].max() if not plot_df.empty else 1000
    x_range = [0, max_events * 1.18]

    apply_custom_layout(
        fig=fig,
        title_text="Top 10 GitHub Actors / Accounts",
        height=400,
        xaxis_title="Observed Events",
        yaxis_title="Actor Account",
        xaxis_range=x_range,
    )
    return fig


def create_top_actions_bar(
    df: pd.DataFrame,
    selected_event_types: Optional[List[str]] = None,
) -> go.Figure:
    """
    Generate horizontal bar chart for the top event-action combinations.
    Preserves 'Not Available' as valid category.
    """
    plot_df = df.copy()
    if selected_event_types:
        plot_df = plot_df[plot_df["event_type"].isin(selected_event_types)]

    plot_df = plot_df.sort_values(by="total_events", ascending=True)

    fig = go.Figure(
        data=[
            go.Bar(
                x=plot_df["total_events"],
                y=plot_df["action_label"],
                orientation="h",
                marker=dict(
                    color=COLOR_PRIMARY_NAVY,
                    line=dict(color=COLOR_ACCENT_HOVER, width=1),
                ),
                text=plot_df["total_events"].apply(lambda v: f"{v:,}"),
                textposition="outside",
                textfont=dict(color=COLOR_SECONDARY_SLATE, size=11),
                hovertemplate=(
                    "<b>%{y}</b><br>"
                    "Total Events: %{x:,}<br>"
                    "<extra></extra>"
                ),
            )
        ]
    )

    max_events = plot_df["total_events"].max() if not plot_df.empty else 1000
    x_range = [0, max_events * 1.22]

    apply_custom_layout(
        fig=fig,
        title_text="Top Event-Action Combinations",
        height=max(400, len(plot_df) * 26),
        xaxis_title="Total Events",
        yaxis_title="Event Type — Action",
        xaxis_range=x_range,
    )
    return fig
