from rest_framework import serializers
from .models import LatestLocation, RawLocationData, UserTrigger


class LatestLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = LatestLocation
        fields = "__all__"


class RawLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = RawLocationData
        fields = "__all__"


class UserTriggerSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserTrigger
        fields = "__all__"