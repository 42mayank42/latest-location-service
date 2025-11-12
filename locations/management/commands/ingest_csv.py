import csv
import time
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from locations.models import RawLocationData, LatestLocation


class Command(BaseCommand):
    help = "Ingest CSV file and stream data according to sts time"

    def add_arguments(self, parser):
        parser.add_argument("csv_file", type=str, help="Path to the CSV file")

    def handle(self, *args, **kwargs):
        csv_file = kwargs["csv_file"]
        self.stdout.write(self.style.SUCCESS(f"Starting ingestion for {csv_file}"))

        with open(csv_file, "r") as file:
            reader = csv.DictReader(file)
            rows = sorted(reader, key=lambda x: x["sts"])

            for row in rows:
                sts_time = parse_datetime(row["sts"])
                timestamp_time = parse_datetime(row["time_stamp"])

                RawLocationData.objects.create(
                    device_id=row["device_fk_id"],
                    latitude=float(row["latitude"]),
                    longitude=float(row["longitude"]),
                    time_stamp=timestamp_time,
                    sts=sts_time
                )

                LatestLocation.objects.update_or_create(
                    device_id=row["device_fk_id"],
                    defaults={
                        "latitude": float(row["latitude"]),
                        "longitude": float(row["longitude"]),
                        "time_stamp": timestamp_time,
                    }
                )

                while timezone.now() < sts_time:
                    time.sleep(1)

        self.stdout.write(self.style.SUCCESS("CSV ingestion completed"))
