## 1. Django Setup

- [x] 1.1 Add Django to project dependencies in `pyproject.toml`.
- [x] 1.2 Create a runnable Django project with `manage.py` and a project settings module.
- [x] 1.3 Create a booking app and add it to `INSTALLED_APPS` alongside Django auth, admin, sessions, messages, staticfiles, and contenttypes.
- [x] 1.4 Configure the default SQLite database and basic project settings needed for local development and tests.

## 2. Booking Models

- [x] 2.1 Implement `Movie`, `Hall`, `Seat`, `Screening`, and `Booking` models in the booking app.
- [x] 2.2 Add `Seat` fields for hall, row, number, and seat type with a uniqueness constraint on hall, row, and number.
- [x] 2.3 Add `Screening` fields for movie, hall, date, and start time with a uniqueness constraint on hall, date, and start time.
- [x] 2.4 Add `Booking` fields for screening, seat, optional registered user, optional guest name, and creation timestamp.
- [x] 2.5 Add a uniqueness constraint on booking screening and seat to prevent double-booking.
- [x] 2.6 Add `Booking.clean()` validation requiring a user or guest name, rejecting seats from another hall, and limiting reservation dates to the current local date through the next 14 days.
- [x] 2.7 Add useful `__str__` methods for every booking-related model.
- [x] 2.8 Generate and keep the initial booking app migration.

## 3. Admin And Documentation

- [x] 3.1 Register `Movie`, `Hall`, `Seat`, `Screening`, and `Booking` in Django admin.
- [x] 3.2 Update project documentation with the database design, model relationships, validation rules, and uniqueness constraints.

## 4. Unit Tests

- [x] 4.1 Add tests for creating movies, halls, seats, screenings, registered-user bookings, and guest bookings.
- [x] 4.2 Add tests for model relationships and `__str__` output.
- [x] 4.3 Add tests for duplicate seat, duplicate screening slot, and duplicate booking constraints.
- [x] 4.4 Add tests for guest/user ownership validation, seat hall consistency validation, and the 14-day reservation window.
- [x] 4.5 Add tests verifying all booking models are registered with Django admin.

## 5. Verification

- [x] 5.1 Run Django system checks.
- [x] 5.2 Run migrations or migration checks to confirm the schema is valid.
- [x] 5.3 Run the unit test suite.
- [x] 5.4 Run formatting and linting commands required by the project where applicable.
