from django.urls import path
from .views import IngestPointView, LatestByDeviceAndTimeView, UserTriggerView

urlpatterns = [
    path("ingest", IngestPointView.as_view(), name="ingest"),
    path("latest/<str:device_id>", LatestByDeviceAndTimeView.as_view(), name="latest"),
    path("trigger/<str:device_id>", UserTriggerView.as_view(), name="trigger"),
]