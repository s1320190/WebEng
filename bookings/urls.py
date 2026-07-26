"""URL routes for the bookings application."""

from django.urls import path

from . import views

app_name = "bookings"

urlpatterns = [
    path("", views.home, name="home"),
    path("movies/", views.movie_list, name="movie_list"),
    path("movies/<int:movie_id>/", views.movie_detail, name="movie_detail"),
    path("screenings/", views.screening_list, name="screening_list"),

    path(
        "screenings/<int:screening_id>/",
        views.screening_detail,
        name="screening_detail",
    ),

    path(
        "screenings/<int:screening_id>/seats/",
        views.screening_seats,
        name="screening_seats",
    ),
    
    path(
        "screenings/<int:screening_id>/seats/<int:seat_id>/book/",
        views.booking_form,
        name="booking_form",
    ),
    path(
        "screenings/<int:screening_id>/seats/<int:seat_id>/book/request/",
        views.booking_request,
        name="booking_request",
    ),
    path(
        "bookings/<int:booking_id>/success/",
        views.booking_success,
        name="booking_success",
    ),
]
