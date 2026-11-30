"""
Views package for GitHub Developer Activity Analytics.
"""

from views.overview import render_overview_page
from views.event_distribution import render_event_distribution_page
from views.temporal_activity import render_temporal_activity_page
from views.repository_analytics import render_repository_page
from views.actor_analytics import render_actor_page
from views.action_analytics import render_action_page
from views.pipeline_quality import render_pipeline_page
from views.export_center import render_export_page
from views.examiner_briefing import render_briefing_page

__all__ = [
    "render_overview_page",
    "render_event_distribution_page",
    "render_temporal_activity_page",
    "render_repository_page",
    "render_actor_page",
    "render_action_page",
    "render_pipeline_page",
    "render_export_page",
    "render_briefing_page",
]
