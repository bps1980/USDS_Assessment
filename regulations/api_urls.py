from django.urls import path
from . import views

urlpatterns = [
    path('wordcount/', views.word_count),
    path('checksum/', views.checksum),
    path('custom/', views.custom_metric),
    path('history/', views.snapshot_history),
]