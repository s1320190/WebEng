"""View functions for browsing movies and creating basic bookings."""

from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Booking, Movie, Screening, Seat


def home(request):
    """Render a simple landing page for the booking application."""
    context = {
        "movies": Movie.objects.all()[:5],
        "screenings": Screening.objects.select_related("movie", "hall")[:5],
    }
    return render(request, "bookings/home.html", context)


def movie_list(request):
    """Render all movies available in the system."""
    return render(request, "bookings/movie_list.html", {"movies": Movie.objects.all()})


def movie_detail(request, movie_id):
    """Render one movie and its screenings."""
    movie = get_object_or_404(Movie, pk=movie_id)
    screenings = movie.screenings.select_related("hall")
    return render(
        request,
        "bookings/movie_detail.html",
        {"movie": movie, "screenings": screenings},
    )


def screening_list(request):
    """Render all screenings ordered by the model default ordering."""
    screenings = Screening.objects.select_related("movie", "hall")
    return render(
        request,
        "bookings/screening_list.html",
        {"screenings": screenings},
    )

def screening_detail(request, screening_id):
    """Render one screening with seat availability information."""
    screening = get_object_or_404(
        Screening.objects.select_related("movie", "hall"),
        pk=screening_id,
    )

    seats = screening.hall.seats.all()

    booked_seat_ids = set(
        screening.bookings.values_list("seat_id", flat=True)
    )

    context = {
        "screening": screening,
        "seats": seats,
        "booked_seat_ids": booked_seat_ids,
        "selected_seat_type": "all",
    }

    return render(
        request,
        "bookings/screening_detail.html",
        context,
    )

def screening_seats(request, screening_id):
    """Return a filtered seat list for an HTMX request."""
    screening = get_object_or_404(
        Screening.objects.select_related("movie", "hall"),
        pk=screening_id,
    )

    seat_type = request.GET.get("seat_type", "all")

    seats = screening.hall.seats.all()

    valid_seat_types = {
        Seat.STANDARD,
        Seat.PREMIUM,
        Seat.ACCESSIBLE,
    }

    if seat_type in valid_seat_types:
        seats = seats.filter(seat_type=seat_type)

    booked_seat_ids = set(
        screening.bookings.values_list("seat_id", flat=True)
    )

    context = {
        "screening": screening,
        "seats": seats,
        "booked_seat_ids": booked_seat_ids,
        "selected_seat_type": seat_type,
    }

    return render(
        request,
        "bookings/partials/seat_list.html",
        context,
    ) 

def booking_form(request, screening_id, seat_id):
    """Render a booking form for a selected screening and seat."""
    screening = get_object_or_404(
        Screening.objects.select_related("movie", "hall"), pk=screening_id
    )
    seat = get_object_or_404(Seat, pk=seat_id, hall=screening.hall)
    return render(
        request,
        "bookings/booking_form.html",
        {"screening": screening, "seat": seat, "errors": []},
    )


@require_POST
def booking_request(request, screening_id, seat_id):
    """Create a booking request for a selected screening and seat."""
    screening = get_object_or_404(
        Screening.objects.select_related("movie", "hall"), pk=screening_id
    )
    seat = get_object_or_404(Seat, pk=seat_id, hall=screening.hall)
    guest_name = request.POST.get("guest_name", "").strip()
    booking = Booking(screening=screening, seat=seat, guest_name=guest_name)

    if request.user.is_authenticated:
        booking.user = request.user

    try:
        booking.full_clean()
        booking.save()
    except (IntegrityError, ValidationError) as error:
        return render(
            request,
            "bookings/booking_form.html",
            {"screening": screening, "seat": seat, "errors": _error_messages(error)},
            status=400,
        )

    return redirect("bookings:booking_success", booking_id=booking.pk)


def booking_success(request, booking_id):
    """Render a confirmation page for a completed booking."""
    booking = get_object_or_404(
        Booking.objects.select_related("screening__movie", "screening__hall", "seat"),
        pk=booking_id,
    )
    return render(request, "bookings/booking_success.html", {"booking": booking})


def _error_messages(error):
    if isinstance(error, ValidationError):
        return error.messages
    return ["This seat could not be booked. It may already be reserved."]
