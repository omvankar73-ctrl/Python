from django.core.management.base import BaseCommand

from venues.models import Venue


class Command(BaseCommand):
    help = "Add the assignment's sample venues without creating duplicates."

    def handle(self, *args, **options):
        samples = [
            ("Ahmedabad Heritage Banquet", "Ahmedabad", "HALL", 240, "42000.00", False),
            ("Riverfront Celebration Lawn", "Ahmedabad", "LAWN", 320, "56000.00", True),
            ("C.G. Road Skyline Terrace", "Ahmedabad", "TERRACE", 120, "28000.00", True),
            ("Bandra Seaside Pavilion", "Mumbai", "HALL", 450, "98000.00", False),
            ("Powai Palm Lawn", "Mumbai", "LAWN", 260, "74000.00", True),
            ("Colaba Harbour Terrace", "Mumbai", "TERRACE", 140, "52000.00", True),
            ("Jaipur Royal Courtyard", "Jaipur", "HALL", 380, "82000.00", False),
            ("Amber Garden Lawn", "Jaipur", "LAWN", 290, "65000.00", True),
            ("Hawa Mahal View Terrace", "Jaipur", "TERRACE", 100, "39000.00", True),
            ("Mysuru Road Convention Hall", "Bengaluru", "HALL", 520, "105000.00", False),
            ("Whitefield Orchid Lawn", "Bengaluru", "LAWN", 310, "68000.00", True),
            ("Indiranagar Rooftop Terrace", "Bengaluru", "TERRACE", 130, "47000.00", True),
            ("Koregaon Park Wedding Hall", "Pune", "HALL", 270, "59000.00", False),
            ("Lonavala Hilltop Lawn", "Pune", "LAWN", 200, "54000.00", True),
        ]
        created = 0
        for name, city, venue_type, capacity, price, is_outdoor in samples:
            _, was_created = Venue.objects.get_or_create(
                name=name,
                city=city,
                defaults={
                    "venue_type": venue_type,
                    "capacity": capacity,
                    "price_per_day": price,
                    "is_outdoor": is_outdoor,
                },
            )
            created += was_created
        self.stdout.write(
            self.style.SUCCESS(
                f"Created {created} sample venues; {Venue.objects.count()} venues total."
            )
        )
