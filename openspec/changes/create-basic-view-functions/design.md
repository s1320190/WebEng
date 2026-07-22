## Context

The project is a Django 4.2 movie booking app with models for movies, halls, seats, screenings, and bookings. The project URL configuration currently exposes only Django admin, so the booking data cannot be browsed through regular application pages.

The initial view layer should be intentionally small: function-based views, simple templates, and URL routes that expose the existing model data without changing the database schema.

## Goals / Non-Goals

**Goals:**
- Add public routes for the home page, browsing movies, and browsing screenings.
- Add a screening detail route that shows screening context and seats grouped by booking state.
- Add a booking form, booking request handler, and booking success page for simple guest bookings.
- Document callable URLs, path arguments, submitted fields, and return values in README.
- Cover the routes with Django view tests.

**Non-Goals:**
- Do not add payment, authentication requirements, or checkout workflows.
- Do not change existing models, migrations, or booking validation rules.
- Do not introduce class-based views or an API framework unless later requirements need them.

## Decisions

- Use function-based Django views in `bookings/views.py` because the requested scope is basic view functions and the app does not yet have view abstractions to preserve.
- Add app-local URL routing in `bookings/urls.py` and include it from `webeng/urls.py` so booking routes remain separated from project-level routes.
- Use Django templates under `bookings/templates/bookings/` to keep rendering conventional and dependency-free.
- Query existing models directly in views with `get_object_or_404` and focused queryset filtering. This keeps the first implementation clear and testable without adding service-layer indirection.
- Use a simple POST handler to create guest bookings through the existing `Booking` model validation, then redirect to a success page. This prepares the project for later form and UX improvements without introducing a new form abstraction yet.

## Risks / Trade-offs

- Basic templates may be visually minimal -> keep markup semantic and easy to extend.
- Direct queries in views can become repetitive as behavior grows -> extract helpers only when repeated logic appears.
- Duplicate or invalid booking requests can fail during validation or database save -> re-render the booking form with a 400 status and a concise error message.
