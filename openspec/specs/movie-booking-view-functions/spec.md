# movie-booking-view-functions Specification

## Purpose
TBD - created by archiving change create-basic-view-functions. Update Purpose after archive.
## Requirements
### Requirement: Home page links to booking entry points
The system SHALL provide a public home page that introduces the booking application and links visitors to movies and screenings.

#### Scenario: Home page renders navigation context
- **WHEN** a visitor opens the home route
- **THEN** the response contains a successful status and includes movie and screening navigation context

### Requirement: Movies can be browsed from a public route
The system SHALL provide a public bookings route that renders a list of movies ordered for browsing.

#### Scenario: Movie list page renders movies
- **WHEN** a visitor opens the movie list route
- **THEN** the response contains a successful status and includes available movies in the rendered context

### Requirement: Movie detail shows upcoming screenings
The system SHALL provide a public movie detail route that renders one movie and its screenings.

#### Scenario: Movie detail page renders screenings
- **WHEN** a visitor opens the detail route for an existing movie
- **THEN** the response contains a successful status and includes that movie with its related screenings

#### Scenario: Missing movie returns not found
- **WHEN** a visitor opens the detail route for a movie that does not exist
- **THEN** the system returns a not found response

### Requirement: Screenings can be browsed from a public route
The system SHALL provide a public screenings route that renders screenings with their movie and hall context.

#### Scenario: Screening list page renders screenings
- **WHEN** a visitor opens the screening list route
- **THEN** the response contains a successful status and includes available screenings in the rendered context

### Requirement: Screening detail shows seat availability context
The system SHALL provide a public screening detail route that renders one screening and enough seat availability context to distinguish booked seats from available seats.

#### Scenario: Screening detail page renders availability
- **WHEN** a visitor opens the detail route for an existing screening
- **THEN** the response contains a successful status and includes the screening, seats for the screening hall, and booked seat identifiers for that screening

#### Scenario: Missing screening returns not found
- **WHEN** a visitor opens the detail route for a screening that does not exist
- **THEN** the system returns a not found response

### Requirement: Booking entry page shows selected screening and seat
The system SHALL provide a public booking form route that renders the selected screening and seat before submission.

#### Scenario: Booking entry page renders selected context
- **WHEN** a visitor opens the booking entry route for an existing screening and a seat in the same hall
- **THEN** the response contains a successful status and includes the selected screening and seat

#### Scenario: Booking entry rejects seat from another hall
- **WHEN** a visitor opens the booking entry route for a screening and a seat from a different hall
- **THEN** the system returns a not found response

### Requirement: Booking request handler creates a guest booking
The system SHALL provide a POST booking request route that creates a booking for the selected screening and seat when the submitted data is valid.

#### Scenario: Valid booking request redirects to success
- **WHEN** a visitor submits a booking request with a guest name for an available seat in the screening hall
- **THEN** the system creates a booking and redirects to the booking success route

#### Scenario: Invalid booking request re-renders form
- **WHEN** a visitor submits a booking request without valid owner information
- **THEN** the system returns the booking form with a bad request status and no booking is created

### Requirement: Booking success page confirms a booking
The system SHALL provide a public booking success route that renders the created booking.

#### Scenario: Booking success page renders confirmation
- **WHEN** a visitor opens the success route for an existing booking
- **THEN** the response contains a successful status and includes that booking

### Requirement: Booking views are reachable through URL configuration
The system SHALL connect bookings app routes to the project URL configuration.

#### Scenario: Booking URLs resolve
- **WHEN** Django resolves the configured booking routes
- **THEN** each route maps to the intended bookings view function

### Requirement: Booking view behavior is covered by tests
The system SHALL include tests for the booking view routes, successful rendering, not found behavior, and seat hall validation for booking entry.

#### Scenario: View tests pass
- **WHEN** the developer runs the Django test suite
- **THEN** the tests verify the basic booking view behavior and pass successfully

### Requirement: README documents callable view URLs
The system SHALL document the callable booking URLs, accepted arguments, and return values in README.

#### Scenario: README describes view routes
- **WHEN** a developer reads the README
- **THEN** it lists the booking view URLs, methods, arguments, and return values

