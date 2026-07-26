"""Create sample production data for the movie booking application."""

from datetime import time, timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from bookings.models import Hall, Movie, Screening, Seat


class Command(BaseCommand):
    help = "Create sample movies, halls, seats, and screenings."

    def handle(self, *args, **options):
        movie, movie_created = Movie.objects.get_or_create(
            title="Avengers",
            defaults={
                "description": (
                    "A superhero action movie used as sample deployment data."
                )
            },
        )

        hall, hall_created = Hall.objects.get_or_create(name="Hall 1")

        seats = [
            ("A", 1, Seat.STANDARD),
            ("A", 2, Seat.PREMIUM),
            ("A", 3, Seat.ACCESSIBLE),
            ("B", 1, Seat.STANDARD),
            ("B", 2, Seat.PREMIUM),
            ("B", 3, Seat.ACCESSIBLE),
        ]

        created_seat_count = 0

        for row, number, seat_type in seats:
            _, created = Seat.objects.update_or_create(
                hall=hall,
                row=row,
                number=number,
                defaults={"seat_type": seat_type},
            )

            if created:
                created_seat_count += 1

        screening_date = timezone.localdate() + timedelta(days=1)

        screening, screening_created = Screening.objects.get_or_create(
            hall=hall,
            date=screening_date,
            start_time=time(hour=18, minute=0),
            defaults={"movie": movie},
        )

        if screening.movie_id != movie.id:
            screening.movie = movie
            screening.save(update_fields=["movie"])

        self.stdout.write(
            self.style.SUCCESS(
                "Sample data created successfully.\n"
                f"Movie created: {movie_created}\n"
                f"Hall created: {hall_created}\n"
                f"New seats created: {created_seat_count}\n"
                f"Screening created: {screening_created}\n"
                f"Screening date: {screening_date}"
            )
        )
