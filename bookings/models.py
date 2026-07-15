"""Database models for movie theater bookings."""

from datetime import timedelta

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Movie(models.Model):
    title = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class Hall(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Seat(models.Model):
    STANDARD = "standard"
    PREMIUM = "premium"
    ACCESSIBLE = "accessible"

    SEAT_TYPE_CHOICES = [
        (STANDARD, "Standard"),
        (PREMIUM, "Premium"),
        (ACCESSIBLE, "Accessible"),
    ]

    hall = models.ForeignKey(Hall, on_delete=models.CASCADE, related_name="seats")
    row = models.CharField(max_length=5)
    number = models.PositiveIntegerField()
    seat_type = models.CharField(
        max_length=20,
        choices=SEAT_TYPE_CHOICES,
        default=STANDARD,
    )

    class Meta:
        ordering = ["hall__name", "row", "number"]
        constraints = [
            models.UniqueConstraint(
                fields=["hall", "row", "number"],
                name="unique_seat_position_per_hall",
            )
        ]

    def __str__(self):
        return f"{self.hall} row {self.row} seat {self.number} ({self.get_seat_type_display()})"


class Screening(models.Model):
    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name="screenings"
    )
    hall = models.ForeignKey(Hall, on_delete=models.CASCADE, related_name="screenings")
    date = models.DateField()
    start_time = models.TimeField()

    class Meta:
        ordering = ["date", "start_time", "hall__name"]
        constraints = [
            models.UniqueConstraint(
                fields=["hall", "date", "start_time"],
                name="unique_screening_slot_per_hall",
            )
        ]

    def __str__(self):
        return f"{self.movie} in {self.hall} on {self.date} at {self.start_time:%H:%M}"


class Booking(models.Model):
    screening = models.ForeignKey(
        Screening,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE, related_name="bookings")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
        blank=True,
        null=True,
    )
    guest_name = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = [
            "screening__date",
            "screening__start_time",
            "seat__row",
            "seat__number",
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["screening", "seat"],
                name="unique_booking_per_screening_seat",
            )
        ]

    def clean(self):
        super().clean()
        errors = {}

        if not self.user_id and not self.guest_name.strip():
            errors["guest_name"] = (
                "Provide a guest name when no registered user is selected."
            )

        if (
            self.screening_id
            and self.seat_id
            and self.seat.hall_id != self.screening.hall_id
        ):
            errors["seat"] = "Seat must belong to the screening hall."

        if self.screening_id:
            today = timezone.localdate()
            latest_date = today + timedelta(days=14)
            if self.screening.date < today or self.screening.date > latest_date:
                errors["screening"] = (
                    "Bookings are only allowed for screenings in the next 14 days."
                )

        if errors:
            raise ValidationError(errors)

    def __str__(self):
        booker = self.user.get_username() if self.user_id else self.guest_name
        return f"{booker} booked {self.seat} for {self.screening}"
