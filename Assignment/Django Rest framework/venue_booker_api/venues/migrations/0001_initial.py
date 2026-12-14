from decimal import Decimal

from django.db import migrations, models


def add_sample_venues(apps, schema_editor):
    Venue = apps.get_model("venues", "Venue")
    samples = [
        ("Sabarmati Grand Hall", "Ahmedabad", "HALL", 500, "85000.00", False),
        ("Marine View Lawn", "Mumbai", "LAWN", 350, "120000.00", True),
        ("Pink City Terrace", "Jaipur", "TERRACE", 180, "45000.00", True),
        ("Bengaluru Garden Pavilion", "Bengaluru", "LAWN", 400, "70000.00", True),
        ("Deccan Celebration Hall", "Pune", "HALL", 300, "60000.00", False),
        ("Tapi Riverside Terrace", "Surat", "TERRACE", 150, "35000.00", True),
    ]
    Venue.objects.using(schema_editor.connection.alias).bulk_create(
        [
            Venue(
                name=name,
                city=city,
                venue_type=venue_type,
                capacity=capacity,
                price_per_day=Decimal(price),
                is_outdoor=is_outdoor,
            )
            for name, city, venue_type, capacity, price, is_outdoor in samples
        ]
    )


def remove_sample_venues(apps, schema_editor):
    Venue = apps.get_model("venues", "Venue")
    Venue.objects.using(schema_editor.connection.alias).filter(
        name__in=[
            "Sabarmati Grand Hall",
            "Marine View Lawn",
            "Pink City Terrace",
            "Bengaluru Garden Pavilion",
            "Deccan Celebration Hall",
            "Tapi Riverside Terrace",
        ]
    ).delete()


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Venue",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=150)),
                ("city", models.CharField(max_length=100)),
                ("venue_type", models.CharField(choices=[("HALL", "Hall"), ("LAWN", "Lawn"), ("TERRACE", "Terrace")], max_length=10)),
                ("capacity", models.IntegerField()),
                ("price_per_day", models.DecimalField(decimal_places=2, max_digits=10)),
                ("is_outdoor", models.BooleanField(default=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.RunPython(add_sample_venues, remove_sample_venues),
    ]
