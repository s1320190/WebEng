"""URL configuration for the WebEng movie booking project."""

from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("", include("bookings.urls")),
    path("admin/", admin.site.urls),
]
