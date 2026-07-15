## Why

The project needs a runnable Django data model foundation for movie theater bookings before application views or workflows can be built. Defining the schema now establishes the relationships, validation, and constraints needed to safely create movies, halls, seats, screenings, and bookings.

## What Changes

- Add Django models for movies, halls, seats, screenings, and bookings.
- Support registered-user bookings through Django's built-in `User` model.
- Support guest bookings using a guest name without introducing a custom authentication model.
- Prevent double-booking by enforcing uniqueness for each screening and seat combination.
- Limit reservation dates to the next 14 days through application-level model validation.
- Provide useful `__str__` methods for all booking-related models.
- Register the new models with Django admin.
- Add unit tests covering model creation, relationships, string representations, constraints, validation, and double-booking prevention.
- Update the project specification to document the database design.

## Capabilities

### New Capabilities

- `movie-booking-database-schema`: Defines the Django database schema, model validation, admin registration, and tests for movie theater booking data.

### Modified Capabilities

- None.

## Impact

- Adds or updates Django app models, migrations, admin registration, and tests.
- Uses Django's built-in authentication user model via `settings.AUTH_USER_MODEL` or `django.contrib.auth.models.User` relationship without creating a custom user model.
- Introduces database-level uniqueness for screening-seat bookings and application-level validation for reservation date limits.
- Updates OpenSpec project documentation for the booking schema.
