"""
Styling and Design System Module for GitHub Developer Activity Analytics.

Implements an executive-grade, minimalist, research-oriented design system.
Adheres strictly to the monochromatic palette: dark charcoal typography,
slate secondary text, muted navy primary accents, subtle borders, and
zero emojis or flashy gradients.
"""

from __future__ import annotations


# Master Color Palette (Muted Monochromatic / Slate-Navy Theme)
COLOR_PRIMARY_NAVY = "#1e3a5f"      # Primary chart and focal accent
COLOR_SECONDARY_SLATE = "#475569"   # Secondary text and labels
COLOR_MUTED_GREY = "#64748b"        # Metadata and subtle descriptions
COLOR_BORDER_LIGHT = "#e2e8f0"      # Clean hairline card/divider border
COLOR_BG_CARD = "#ffffff"           # Pure white card background
COLOR_BG_LIGHT = "#f8fafc"          # Light slate container background
COLOR_TEXT_CHARCOAL = "#0f172a"     # Primary dark typography
COLOR_ACCENT_HOVER = "#2b4c7e"      # Muted hover accent

# Sequential monochrome/slate scale for multi-category charts
PALETTE_MONOCHROME_SERIES = [
    "#1e3a5f",  # Deep Navy
    "#25466d",
    "#2d537c",
    "#36608c",
    "#406e9b",
    "#4c7cab",
    "#598bbb",
    "#689acb",
    "#77a9dc",
    "#87b9ed",
    "#98c8fe",
    "#a9d4fe",
    "#bae0fe",
    "#cbecfe",
    "#ddf4fe",
    "#eaf6ff",
]


CUSTOM_CSS = """
<style>
/* Global reset and base typography */
html, body, [class*="css"] {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #0f172a;
}

/* Remove default extra streamlit spacing */
.block-container {
    padding-top: 1.8rem;
    padding-bottom: 3rem;
    padding-left: 2.5rem;
    padding-right: 2.5rem;
    max-width: 1400px;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background-color: #f8fafc;
    border-right: 1px solid #e2e8f0;
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
    padding-left: 1.5rem;
    padding-right: 1.5rem;
}

/* Sidebar headers */
.sidebar-section-title {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #64748b;
    margin-bottom: 0.75rem;
    margin-top: 1.25rem;
}

/* Top Executive Header */
.dashboard-header {
    margin-bottom: 1.5rem;
    padding-bottom: 1rem;
    border-bottom: 1px solid #e2e8f0;
}

.dashboard-eyebrow {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: #1e3a5f;
    margin-bottom: 0.25rem;
}

.dashboard-title {
    font-size: 1.85rem;
    font-weight: 700;
    color: #0f172a;
    line-height: 1.2;
    margin: 0 0 0.4rem 0;
}

.dashboard-subtitle {
    font-size: 0.95rem;
    font-weight: 400;
    color: #475569;
    margin: 0;
}

/* Metadata pills bar */
.metadata-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 0.6rem;
    align-items: center;
    margin-top: 0.75rem;
}

.metadata-pill {
    display: inline-block;
    font-size: 0.75rem;
    font-weight: 500;
    color: #334155;
    background-color: #f1f5f9;
    padding: 0.2rem 0.6rem;
    border-radius: 4px;
    border: 1px solid #cbd5e1;
}

.metadata-pill strong {
    color: #0f172a;
}

/* Section Containers & Headers */
.section-wrapper {
    margin-top: 2rem;
    margin-bottom: 1.5rem;
}

.section-eyebrow {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #64748b;
    margin-bottom: 0.2rem;
}

.section-title {
    font-size: 1.3rem;
    font-weight: 600;
    color: #0f172a;
    margin: 0 0 0.25rem 0;
}

.section-description {
    font-size: 0.85rem;
    color: #64748b;
    margin-bottom: 1rem;
}

/* Executive KPI Card */
.kpi-card {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 1.1rem 1.25rem;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.kpi-label {
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #64748b;
    margin-bottom: 0.4rem;
}

.kpi-value {
    font-size: 1.85rem;
    font-weight: 700;
    color: #0f172a;
    line-height: 1.1;
    margin-bottom: 0.35rem;
}

.kpi-subtext {
    font-size: 0.75rem;
    color: #475569;
}

/* Analytical Insight Box */
.insight-box {
    background-color: #f8fafc;
    border-left: 3px solid #1e3a5f;
    border-top: 1px solid #e2e8f0;
    border-right: 1px solid #e2e8f0;
    border-bottom: 1px solid #e2e8f0;
    border-radius: 0 6px 6px 0;
    padding: 0.9rem 1.2rem;
    margin-top: 1rem;
    margin-bottom: 1rem;
}

.insight-header {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #1e3a5f;
    margin-bottom: 0.35rem;
}

.insight-text {
    font-size: 0.85rem;
    color: #334155;
    line-height: 1.5;
    margin: 0;
}

/* Pipeline Architecture Step Box */
.pipeline-container {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin: 1.2rem 0;
    align-items: center;
}

.pipeline-step {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 0.5rem 0.8rem;
    font-size: 0.8rem;
    font-weight: 600;
    color: #1e3a5f;
    text-align: center;
}

.pipeline-step small {
    display: block;
    font-size: 0.68rem;
    font-weight: 400;
    color: #64748b;
}

.pipeline-arrow {
    font-size: 0.85rem;
    color: #94a3b8;
    font-weight: bold;
}

/* Clean Streamlit component overrides */
div[data-testid="stMetricValue"] {
    font-size: 1.7rem;
    font-weight: 700;
    color: #0f172a;
}

div[data-testid="stMetricLabel"] {
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #64748b;
}

/* Clean download buttons */
.stDownloadButton > button {
    background-color: #ffffff;
    color: #1e3a5f;
    border: 1px solid #cbd5e1;
    font-size: 0.8rem;
    font-weight: 500;
    padding: 0.35rem 0.75rem;
    border-radius: 4px;
    transition: all 0.15s ease-in-out;
}

.stDownloadButton > button:hover {
    background-color: #f1f5f9;
    border-color: #1e3a5f;
    color: #0f172a;
}

/* Page Navigation Footer Container */
.page-nav-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 1px solid #e2e8f0;
    padding-top: 1.5rem;
    margin-top: 2.5rem;
    margin-bottom: 1.5rem;
}

/* Export Panel Box */
.export-panel-card {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 1.25rem 1.5rem;
    margin-bottom: 1.5rem;
}

.export-panel-header {
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #1e3a5f;
    margin-bottom: 0.5rem;
}

.export-panel-desc {
    font-size: 0.82rem;
    color: #64748b;
    margin-bottom: 1rem;
}

/* Primary refresh action button */
.stButton > button {
    font-size: 0.82rem;
    font-weight: 600;
    border-radius: 4px;
    transition: all 0.15s ease-in-out;
}

/* Expander styling */
.streamlit-expanderHeader {
    font-size: 0.85rem;
    font-weight: 600;
    color: #1e3a5f;
}
</style>
"""


def render_executive_header(date_str: str, timezone_str: str, record_count: int, reload_time_str: str) -> str:
    """Render the dashboard header with metadata badges."""
    return f"""
    <div class="dashboard-header">
        <div class="dashboard-eyebrow">Enterprise Big Data Analytics</div>
        <h1 class="dashboard-title">Global GitHub Developer Activity Analytics</h1>
        <p class="dashboard-subtitle">Big Data Analytics using Apache Hadoop, Spark and Hive</p>
        <div class="metadata-bar">
            <span class="metadata-pill">Dataset Date: <strong>{date_str}</strong></span>
            <span class="metadata-pill">Timezone: <strong>{timezone_str}</strong></span>
            <span class="metadata-pill">Total Event Records: <strong>{record_count:,}</strong></span>
            <span class="metadata-pill">Status: <strong>Hive Analytics Export Verified</strong></span>
            <span class="metadata-pill">Data Loaded: <strong>{reload_time_str}</strong></span>
        </div>
    </div>
    """


def render_kpi_card(label: str, value: str, subtext: str = "") -> str:
    """Render a clean, minimalist KPI card."""
    subtext_html = f'<div class="kpi-subtext">{subtext}</div>' if subtext else ""
    return f"""
    <div class="kpi-card">
        <div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        {subtext_html}
    </div>
    """


def render_insight_box(title: str, content: str) -> str:
    """Render an analytical observation or methodology callout."""
    return f"""
    <div class="insight-box">
        <div class="insight-header">{title}</div>
        <div class="insight-text">{content}</div>
    </div>
    """


def render_section_header(eyebrow: str, title: str, description: str = "") -> str:
    """Render a section header with consistent typographic hierarchy."""
    desc_html = f'<div class="section-description">{description}</div>' if description else ""
    return f"""
    <div class="section-wrapper">
        <div class="section-eyebrow">{eyebrow}</div>
        <h2 class="section-title">{title}</h2>
        {desc_html}
    </div>
    """


def render_pipeline_diagram() -> str:
    """Render the end-to-end data processing pipeline diagram."""
    return """
    <div class="pipeline-container">
        <div class="pipeline-step">
            GH Archive
            <small>JSON Public Stream</small>
        </div>
        <div class="pipeline-arrow">&rarr;</div>
        <div class="pipeline-step">
            Hadoop HDFS
            <small>Distributed Raw Storage</small>
        </div>
        <div class="pipeline-arrow">&rarr;</div>
        <div class="pipeline-step">
            Apache Spark
            <small>ETL & Schema Projection</small>
        </div>
        <div class="pipeline-arrow">&rarr;</div>
        <div class="pipeline-step">
            Parquet Storage
            <small>Columnar Partitioned Format</small>
        </div>
        <div class="pipeline-arrow">&rarr;</div>
        <div class="pipeline-step">
            Apache Hive
            <small>External Tables & SQL Aggregations</small>
        </div>
        <div class="pipeline-arrow">&rarr;</div>
        <div class="pipeline-step">
            TSV Exports
            <small>VirtualBox Shared Folder</small>
        </div>
        <div class="pipeline-arrow">&rarr;</div>
        <div class="pipeline-step" style="border-color: #1e3a5f; background-color: #f1f5f9;">
            Streamlit Dashboard
            <small>Analytical Presentation Layer</small>
        </div>
    </div>
    """
