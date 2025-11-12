from django.shortcuts import render

from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


from .models import LatestLocation, RawLocationData, UserTrigger
from .serializers import *


class IngestPointView(APIView):
    """Ingest a single datapoint. Use this for programmatic streams.
    Expects: device_id, latitude, longitude, time_stamp (ISO), sts (ISO)
    Processes only when sts <= now; otherwise stores raw but skips latest update.
    """


    def post(self, request):
        ser = RawLocationSerializer(data=request.data)
        if not ser.is_valid():
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
        raw = ser.save()


        # Only update latest when available
        if raw.sts <= timezone.now():
            LatestLocation.objects.update_or_create(
                device_id=raw.device_id,
                defaults={
                "latitude": raw.latitude,
                "longitude": raw.longitude,
                "time_stamp": raw.time_stamp,
                },
            )
        return Response({"ok": True}, status=201)


class UserTriggerView(APIView):

    def post(self, request, device_id):
        # Expect: { "is_on": true } or { "is_on": false }
        is_on = request.data.get("is_on")

        if is_on is None:
            return Response(
                {"detail": "Missing 'is_on' in request body"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Create or update the record
        obj, created = UserTrigger.objects.update_or_create(
            device_id=device_id,
            defaults={"is_on": bool(is_on)}
        )

        return Response(UserTriggerSerializer(obj).data, status=200)

class LatestByDeviceAndTimeView(APIView):
    """GET /api/latest/<device_id>?time=ISO8601
    Returns the latest record known at or before the given time.
    If no time is provided, returns current LatestLocation row.
    """

    def get(self, request, device_id):
        t = request.GET.get("time")

        # Case 1: No time parameter -> return LatestLocation
        if not t:
            obj = LatestLocation.objects.filter(device_id=device_id).first()
            if not obj:
                return Response({"detail": "Not found"}, status=404)
            return Response(LatestLocationSerializer(obj).data)

        # Case 2: Time parameter provided -> fetch raw data up to that time
        try:
            from django.utils.dateparse import parse_datetime
            qtime = parse_datetime(t)
            if qtime is None:
                raise ValueError()
        except Exception:
            return Response({"detail": "Invalid time format"}, status=400)

        # Query raw data at or before qtime
        raw = (
            RawLocationData.objects
            .filter(device_id=device_id, sts__lte=qtime)
            .order_by("-time_stamp")
            .first()
        )

        if not raw:
            return Response({"detail": "No data found for given time"}, status=404)

        data = {
            "device_id": raw.device_id,
            "latitude": raw.latitude,
            "longitude": raw.longitude,
            "time_stamp": raw.time_stamp,
        }

        return Response(data)
