from django.contrib.auth.models import User
from django.db import models


class Venue(models.Model):
    HALL = "HALL"
    LAWN = "LAWN"
    TERRACE = "TERRACE"
    VENUE_TYPE_CHOICES = [
        (HALL, "Hall"),
        (LAWN, "Lawn"),
        (TERRACE, "Terrace"),
    ]

    name = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    venue_type = models.CharField(max_length=10, choices=VENUE_TYPE_CHOICES)
    capacity = models.IntegerField()
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    is_outdoor = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="venues",
    )

    def __str__(self):
        return f"{self.name} ({self.city})"
