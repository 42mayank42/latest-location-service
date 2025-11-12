from django.contrib import admin
from .models import RawLocationData, LatestLocation, UserTrigger

# Register your models here.


@admin.register(RawLocationData)
class RawAdmin(admin.ModelAdmin):
    list_display = ("device_id", "latitude", "longitude", "time_stamp", "sts")
    list_filter = ("device_id",)


@admin.register(LatestLocation)
class LatestAdmin(admin.ModelAdmin):
    list_display = ("device_id", "latitude", "longitude", "time_stamp", "updated_at")


@admin.register(UserTrigger)
class UserTriggerAdmin(admin.ModelAdmin):
    list_display = ("device_id", "is_on", "last_trigger_time")