"""Tests for movie booking database models."""

from datetime import time, timedelta

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.test import TestCase
from django.utils import timezone

from .models import Booking, Hall, Movie, Screening, Seat


class BookingModelTests(TestCase):
    def setUp(self):
        self.movie = Movie.objects.create(title="The Matrix")
        self.hall = Hall.objects.create(name="Hall 1")
        self.seat = Seat.objects.create(
            hall=self.hall,
            row="A",
            number=1,
            seat_type=Seat.PREMIUM,
        )
        self.screening = Screening.objects.create(
            movie=self.movie,
            hall=self.hall,
            date=timezone.localdate() + timedelta(days=1),
            start_time=time(19, 30),
        )

    def test_movie_hall_seat_screening_creation_relationships_and_strings(self):
        self.assertEqual(str(self.movie), "The Matrix")
        self.assertEqual(str(self.hall), "Hall 1")
        self.assertEqual(self.seat.hall, self.hall)
        self.assertEqual(str(self.seat), "Hall 1 row A seat 1 (Premium)")
        self.assertEqual(self.screening.movie, self.movie)
        self.assertEqual(self.screening.hall, self.hall)
        self.assertEqual(
            str(self.screening),
            f"The Matrix in Hall 1 on {self.screening.date} at 19:30",
        )

    def test_registered_user_booking_creation_relationships_and_string(self):
        user = get_user_model().objects.create_user(username="alice", password="secret")

        booking = Booking.objects.create(
            screening=self.screening,
            seat=self.seat,
            user=user,
        )

        self.assertEqual(booking.user, user)
        self.assertEqual(booking.screening, self.screening)
        self.assertEqual(booking.seat, self.seat)
        self.assertIn("alice booked", str(booking))
        self.assertIn("The Matrix", str(booking))

    def test_guest_booking_creation(self):
        booking = Booking.objects.create(
            screening=self.screening,
            seat=self.seat,
            guest_name="Guest Booker",
        )

        self.assertIsNone(booking.user)
        self.assertEqual(booking.guest_name, "Guest Booker")
        self.assertIn("Guest Booker booked", str(booking))

    def test_duplicate_seat_position_in_same_hall_is_rejected(self):
        with self.assertRaises(IntegrityError):
            Seat.objects.create(hall=self.hall, row="A", number=1)

    def test_same_seat_position_in_different_halls_is_allowed(self):
        other_hall = Hall.objects.create(name="Hall 2")

        seat = Seat.objects.create(hall=other_hall, row="A", number=1)

        self.assertEqual(seat.hall, other_hall)

    def test_duplicate_screening_slot_in_same_hall_is_rejected(self):
        with self.assertRaises(IntegrityError):
            Screening.objects.create(
                movie=self.movie,
                hall=self.hall,
                date=self.screening.date,
                start_time=self.screening.start_time,
            )

    def test_duplicate_booking_for_screening_and_seat_is_rejected(self):
        Booking.objects.create(
            screening=self.screening,
            seat=self.seat,
            guest_name="First Guest",
        )

        with self.assertRaises(IntegrityError):
            Booking.objects.create(
                screening=self.screening,
                seat=self.seat,
                guest_name="Second Guest",
            )

    def test_booking_requires_user_or_guest_name(self):
        booking = Booking(screening=self.screening, seat=self.seat)

        with self.assertRaises(ValidationError) as context:
            booking.full_clean()

        self.assertIn("guest_name", context.exception.message_dict)

    def test_booking_rejects_seat_from_another_hall(self):
        other_hall = Hall.objects.create(name="Hall 2")
        other_seat = Seat.objects.create(hall=other_hall, row="A", number=1)
        booking = Booking(
            screening=self.screening,
            seat=other_seat,
            guest_name="Guest Booker",
        )

        with self.assertRaises(ValidationError) as context:
            booking.full_clean()

        self.assertIn("seat", context.exception.message_dict)

    def test_booking_inside_14_day_reservation_window_is_valid(self):
        screening = Screening.objects.create(
            movie=self.movie,
            hall=self.hall,
            date=timezone.localdate() + timedelta(days=14),
            start_time=time(21, 0),
        )
        booking = Booking(
            screening=screening, seat=self.seat, guest_name="Guest Booker"
        )

        booking.full_clean()

    def test_booking_outside_14_day_reservation_window_is_rejected(self):
        screening = Screening.objects.create(
            movie=self.movie,
            hall=self.hall,
            date=timezone.localdate() + timedelta(days=15),
            start_time=time(21, 0),
        )
        booking = Booking(
            screening=screening, seat=self.seat, guest_name="Guest Booker"
        )

        with self.assertRaises(ValidationError) as context:
            booking.full_clean()

        self.assertIn("screening", context.exception.message_dict)

    def test_booking_for_past_screening_is_rejected(self):
        screening = Screening.objects.create(
            movie=self.movie,
            hall=self.hall,
            date=timezone.localdate() - timedelta(days=1),
            start_time=time(21, 0),
        )
        booking = Booking(
            screening=screening, seat=self.seat, guest_name="Guest Booker"
        )

        with self.assertRaises(ValidationError) as context:
            booking.full_clean()

        self.assertIn("screening", context.exception.message_dict)

    def test_booking_models_are_registered_in_admin(self):
        for model in [Movie, Hall, Seat, Screening, Booking]:
            self.assertTrue(admin.site.is_registered(model))
