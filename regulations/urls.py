from django.urls import path
from .views import (
    dashboard_view,
    word_count,
    checksum,
    custom_metric,
    snapshot_history,
    dashboard_data_api,
)

urlpatterns = [
    path("dashboard/", dashboard_view, name="dashboard"),
    path("dashboard-data/", dashboard_data_api, name="dashboard-data"),
    path("wordcount/", word_count, name="wordcount"),
    path("checksum/", checksum, name="checksum"),
    path("custom/", custom_metric, name="custom"),
    path("history/", snapshot_history, name="history"),
]
