from django.urls import path
from .views import IntentDetectionView

urlpatterns = [
    path("intents/",IntentDetectionView.as_view(),name = "Intent-detection"),
]