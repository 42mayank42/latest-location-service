from django.db import models

# Create your models here.

class RawLocationData(models.Model):
    device_id = models.CharField(max_length=100, db_index=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    time_stamp = models.DateTimeField(help_text="Data generation time")
    sts = models.DateTimeField(help_text="When this datapoint becomes available")
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        indexes = [
        models.Index(fields=["device_id", "time_stamp"]),
        models.Index(fields=["sts"]),
        ]
        ordering = ["sts", "time_stamp"]


class LatestLocation(models.Model):
    device_id = models.CharField(max_length=100, primary_key=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    time_stamp = models.DateTimeField() # generation time of the latest datapoint
    updated_at = models.DateTimeField(auto_now=True)


class UserTrigger(models.Model):
    device_id = models.CharField(max_length=100, primary_key=True)
    is_on = models.BooleanField(default=False)
    last_trigger_time = models.DateTimeField(auto_now=True)
