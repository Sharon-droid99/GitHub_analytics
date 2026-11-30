"""
Global GitHub Developer Activity Analytics - Multi-Page Enterprise Dashboard.

Big Data Analytics using Apache Hadoop, Apache Spark, and Apache Hive.
Built for academic defense and enterprise presentation with dedicated comparative
pages, integrated file export options, and multi-page navigation.
"""

from __future__ import annotations

import streamlit as st

from styles import CUSTOM_CSS
from views.common import get_dataset_bundle
from views.overview import render_overview_page
from views.event_distribution import render_event_distribution_page
from views.temporal_activity import render_temporal_activity_page
from views.repository_analytics import render_repository_page
from views.actor_analytics import render_actor_page
from views.action_analytics import render_action_page
from views.pipeline_quality import render_pipeline_page
from views.export_center import render_export_page
from views.examiner_briefing import render_briefing_page


# Streamlit Page Configuration - Strict minimalist aesthetic, no emojis
st.set_page_config(
    page_title="Global GitHub Developer Activity Analytics",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject Global Monochromatic Design System Styles
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# Define Page Handlers with bi-directional inter-page navigation
p_overview = st.Page(
    lambda: render_overview_page(next_page=p_events, export_page=p_export),
    title="Executive Overview",
    url_path="overview",
    default=True,
)

p_events = st.Page(
    lambda: render_event_distribution_page(prev_page=p_overview, next_page=p_temporal, export_page=p_export),
    title="Event Distribution",
    url_path="event-distribution",
)

p_temporal = st.Page(
    lambda: render_temporal_activity_page(prev_page=p_events, next_page=p_repos, export_page=p_export),
    title="Temporal Activity",
    url_path="temporal-activity",
)

p_repos = st.Page(
    lambda: render_repository_page(prev_page=p_temporal, next_page=p_actors, export_page=p_export),
    title="Repository Comparison",
    url_path="repository-comparison",
)

p_actors = st.Page(
    lambda: render_actor_page(prev_page=p_repos, next_page=p_actions, export_page=p_export),
    title="GitHub Actor Comparison",
    url_path="actor-comparison",
)

p_actions = st.Page(
    lambda: render_action_page(prev_page=p_actors, next_page=p_pipeline, export_page=p_export),
    title="Event Action Comparison",
    url_path="action-comparison",
)

p_pipeline = st.Page(
    lambda: render_pipeline_page(prev_page=p_actions, next_page=p_export, export_page=p_export),
    title="Pipeline & Data Quality",
    url_path="pipeline-quality",
)

p_export = st.Page(
    lambda: render_export_page(prev_page=p_pipeline, next_page=p_briefing),
    title="Data Export Center",
    url_path="export-center",
)

p_briefing = st.Page(
    lambda: render_briefing_page(prev_page=p_export, export_page=p_export),
    title="Examiner Project Briefing",
    url_path="examiner-briefing",
)


# Multi-Page Navigation Configuration
pg = st.navigation(
    {
        "Comparative Analytics": [
            p_overview,
            p_events,
            p_temporal,
            p_repos,
            p_actors,
            p_actions,
        ],
        "System & Data Hub": [
            p_pipeline,
            p_export,
            p_briefing,
        ],
    }
)


# Sidebar Global Controls & System Status
with st.sidebar:
    st.markdown('<div class="sidebar-section-title">Data Source Controls</div>', unsafe_allow_html=True)
    if st.button("Reload Source Data", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    bundle = get_dataset_bundle()
    st.markdown(
        f"""
        <div style="font-size: 0.74rem; color: #64748b; line-height: 1.5; margin-top: 0.5rem; margin-bottom: 1rem;">
            <strong>Source:</strong> Apache Hive Exports<br>
            <strong>Files Loaded:</strong> {bundle.total_files_loaded} / {bundle.total_files_expected}<br>
            <strong>Integrity:</strong> {"Verified Pass" if bundle.is_all_valid else "Validation Warning"}<br>
            <strong>Total Events:</strong> {bundle.total_events_calculated:,}<br>
            <strong>Last Reload:</strong> {bundle.loaded_at_utc}
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sidebar-section-title">Export Shortcut</div>', unsafe_allow_html=True)
    if st.button("Open Data Export Center", key="sidebar_goto_export", use_container_width=True):
        st.switch_page(p_export)

    st.markdown(
        """
        <div style="font-size: 0.7rem; color: #94a3b8; border-top: 1px solid #e2e8f0; padding-top: 1rem; margin-top: 1.5rem;">
            MSc Data Science Big Data Analytics<br>
            Multi-Page Architecture (Streamlit 1.45)
        </div>
        """,
        unsafe_allow_html=True,
    )


# Execute Active Page
pg.run()
