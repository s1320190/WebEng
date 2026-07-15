## Context

The repository is currently a minimal Python project managed by `uv`, with no Django project, app, or Django dependency configured yet. This change establishes the first runnable Django foundation for a movie theater booking system by adding the framework setup, booking models, migrations, admin registration, and model tests.

The data model must support predefined movies, halls, seats, screenings, registered users, guest bookings, and safe seat reservation behavior. Django's built-in authentication user model will be used; no custom authentication model will be introduced.

## Goals / Non-Goals

**Goals:**

- Add Django as an application dependency and create a runnable Django project structure.
- Create a booking app containing `Movie`, `Hall`, `Seat`, `Screening`, and `Booking` models.
- Enforce double-booking prevention with a database uniqueness constraint on booking `screening` and `seat`.
- Enforce the 14-day reservation window with Django model validation.
- Register booking models in Django admin.
- Add unit tests for model creation, relationships, string output, validation, uniqueness constraints, and duplicate booking prevention.
- Document the database design in the project specification.

**Non-Goals:**

- Build booking views, forms, templates, APIs, payment handling, or seat-map UI.
- Add custom authentication or replace Django's built-in `User` model.
- Implement production deployment settings or external database configuration.

## Decisions

- Use a dedicated Django app for booking domain models. Keeping movie, hall, seat, screening, and booking data in one app is sufficient for the initial schema and avoids premature app splitting.
- Use Django's built-in authentication system and reference users through the configured auth user model. This satisfies the registered-user requirement while keeping the project compatible with Django defaults.
- Model guest bookings with a nullable user relation and a `guest_name` field. Application validation will require either a registered user or a guest name so both booking modes are supported without separate booking tables.
- Store seat identity as `hall`, `row`, `number`, and `seat_type`, with a uniqueness constraint on `hall`, `row`, and `number`. This prevents duplicate physical seats in the same hall while allowing the same row and number in different halls.
- Store screenings as `movie`, `hall`, `date`, and `start_time`. A uniqueness constraint on `hall`, `date`, and `start_time` prevents overlapping duplicate screening records at the same exact slot.
- Enforce double-booking prevention with a database-level unique constraint on `Booking(screening, seat)`. This is stronger than application-only validation and protects concurrent writes.
- Enforce reservation-date limits in `Booking.clean()` using Django's timezone-local date. Database constraints are not used for this because the allowed date window is relative to the current date and changes over time.
- Validate that a booked seat belongs to the screening's hall in `Booking.clean()`. This preserves relational consistency that cannot be expressed by a simple foreign key.

## Risks / Trade-offs

- Database uniqueness errors can surface as `IntegrityError` if callers skip model validation. Mitigation: tests should cover both validation-level behavior and database constraint behavior where appropriate.
- Application-level date validation only runs when `full_clean()` is called or when Django forms/admin invoke validation. Mitigation: document the behavior and ensure tests call validation explicitly.
- A nullable user plus guest name requires validation to avoid anonymous empty bookings. Mitigation: add `Booking.clean()` rules and tests for registered and guest booking creation.
- The initial schema does not prevent all real-world scheduling conflicts such as different movie durations overlapping in the same hall. Mitigation: keep this out of scope until movie durations or scheduling requirements are introduced.

## Migration Plan

1. Add Django and pytest-related test dependencies if they are not already present.
2. Create the Django project and booking app.
3. Add models, validation, admin registration, and migrations.
4. Run migrations against the default development SQLite database.
5. Run the model test suite.

Rollback is limited to reverting the new Django project/app files, dependency additions, and generated migrations before any production data exists.

## Open Questions

- None for the initial schema. Seat pricing, movie durations, screening overlap detection, and booking status lifecycles can be introduced in later changes when required.
