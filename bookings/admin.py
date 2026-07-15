"""Admin registrations for booking models."""

from django.contrib import admin

from .models import Booking, Hall, Movie, Screening, Seat


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ["title"]
    search_fields = ["title"]


@admin.register(Hall)
class HallAdmin(admin.ModelAdmin):
    list_display = ["name"]
    search_fields = ["name"]


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ["hall", "row", "number", "seat_type"]
    list_filter = ["hall", "seat_type"]


@admin.register(Screening)
class ScreeningAdmin(admin.ModelAdmin):
    list_display = ["movie", "hall", "date", "start_time"]
    list_filter = ["hall", "date"]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ["screening", "seat", "user", "guest_name", "created_at"]
    list_filter = ["screening__date", "screening__hall"]
    search_fields = ["user__username", "guest_name"]
