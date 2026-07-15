## Purpose

TBD - Documents the movie booking database schema capability.

## Requirements

### Requirement: Django project is runnable
The system SHALL include a runnable Django project configuration with a booking app installed and Django authentication enabled.

#### Scenario: Django checks run
- **WHEN** the developer runs Django's project validation command
- **THEN** the project loads successfully with the booking app and Django authentication available

### Requirement: Movies are stored as predefined records
The system SHALL provide a `Movie` model for predefined movies that can be referenced by screenings.

#### Scenario: Movie is created
- **WHEN** a movie record is created with its required fields
- **THEN** the movie can be saved and represented with a useful string value

### Requirement: Halls contain unique seats
The system SHALL provide `Hall` and `Seat` models where each seat belongs to one hall and stores row, number, and seat type.

#### Scenario: Seat belongs to hall
- **WHEN** a seat is created for a hall
- **THEN** the seat relationship points back to that hall and the seat string identifies its hall, row, number, and type

#### Scenario: Duplicate seat position is rejected in a hall
- **WHEN** two seats are created with the same hall, row, and number
- **THEN** the system prevents the duplicate physical seat from being saved

### Requirement: Screenings connect movie, hall, date, and start time
The system SHALL provide a `Screening` model that connects one movie, one hall, a screening date, and a start time.

#### Scenario: Screening relationships are available
- **WHEN** a screening is created for a movie and hall
- **THEN** the screening exposes its movie and hall relationships and has a useful string representation containing the movie, hall, date, and start time

#### Scenario: Duplicate hall time slot is rejected
- **WHEN** two screenings are created for the same hall, date, and start time
- **THEN** the system prevents the duplicate hall time slot from being saved

### Requirement: Registered users can book seats
The system SHALL allow a booking to be associated with Django's built-in user model for registered-user bookings.

#### Scenario: Registered user booking is created
- **WHEN** a booking is created for a screening and seat with a registered user
- **THEN** the booking is saved and references that user

### Requirement: Guests can book seats by name
The system SHALL allow a booking to be created without a registered user when a guest name is provided.

#### Scenario: Guest booking is created
- **WHEN** a booking is created for a screening and seat with a guest name and no user
- **THEN** the booking is saved and exposes the guest name

#### Scenario: Booking requires an owner
- **WHEN** a booking is validated without a registered user and without a guest name
- **THEN** validation fails

### Requirement: Seat bookings are unique per screening
The system SHALL prevent the same seat from being booked more than once for the same screening.

#### Scenario: Duplicate booking is rejected
- **WHEN** a booking already exists for a screening and seat
- **THEN** creating another booking for the same screening and seat is rejected by the database constraint

### Requirement: Booking validation enforces hall consistency
The system SHALL reject a booking when the selected seat does not belong to the screening's hall.

#### Scenario: Seat from another hall is rejected
- **WHEN** a booking is validated with a screening in one hall and a seat from another hall
- **THEN** validation fails

### Requirement: Reservation dates are limited to the next 14 days
The system SHALL validate bookings so reservations are only allowed for screenings dated from the current local date through the next 14 days.

#### Scenario: Booking inside reservation window is valid
- **WHEN** a booking is validated for a screening dated within the next 14 days
- **THEN** validation succeeds

#### Scenario: Booking outside reservation window is rejected
- **WHEN** a booking is validated for a screening dated more than 14 days after the current local date
- **THEN** validation fails

### Requirement: Booking models are available in Django admin
The system SHALL register all booking-related models with Django admin.

#### Scenario: Admin registration exists
- **WHEN** Django admin loads
- **THEN** movies, halls, seats, screenings, and bookings are registered for administration

### Requirement: Model behavior is covered by unit tests
The system SHALL include unit tests for booking model creation, relationships, string representations, constraints, validation, and double-booking prevention.

#### Scenario: Model tests pass
- **WHEN** the developer runs the test suite
- **THEN** the tests verify the database schema behavior and pass successfully

### Requirement: Project specification documents the database design
The system SHALL update the project specification to describe the movie booking database design and its key constraints.

#### Scenario: Specification describes schema
- **WHEN** a developer reads the project specification
- **THEN** it documents movies, halls, seats, screenings, bookings, user and guest booking support, 14-day reservation validation, and double-booking prevention
