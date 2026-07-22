## Why

The booking app currently defines the core movie booking data model, but users have no public-facing pages for discovering movies, viewing available screenings, or starting a booking flow. Adding basic view functions provides the first usable web interface over the existing schema.

## What Changes

- Add basic Django view functions for the bookings app that render the home page, movies, screenings, booking form, booking request handling, and booking success page.
- Add URL routes for the new booking views and include them from the project URL configuration.
- Add minimal templates required by the views so pages render successfully.
- Update README documentation with callable URLs, arguments, and return values.
- Add tests that verify each view returns the expected response and uses the intended data.

## Capabilities

### New Capabilities
- `movie-booking-view-functions`: Public view functions and routes for browsing movies, inspecting screenings, and opening booking pages.

### Modified Capabilities

## Impact

- Affected code: `bookings/views.py`, `bookings/urls.py`, `webeng/urls.py`, booking templates, view tests, and `README.md`.
- APIs: Adds browser-facing URL routes for the bookings app.
- Dependencies: No new third-party dependencies expected.
