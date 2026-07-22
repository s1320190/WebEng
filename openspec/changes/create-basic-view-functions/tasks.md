## 1. Routing and Views

- [x] 1.1 Create `bookings/views.py` with function-based views for movie list, movie detail, screening detail, and booking entry.
- [x] 1.2 Implement movie list and movie detail queries using existing `Movie` and `Screening` models.
- [x] 1.3 Implement screening detail context with hall seats and booked seat identifiers for the selected screening.
- [x] 1.4 Implement booking entry context and return not found when the selected seat does not belong to the screening hall.
- [x] 1.5 Add `bookings/urls.py` with named routes for each view and include those routes from `webeng/urls.py`.
- [x] 1.6 Add home, screening list, booking request, and booking success view functions for Exercise 6.

## 2. Templates

- [x] 2.1 Add templates under `bookings/templates/bookings/` for movie list, movie detail, screening detail, and booking entry.
- [x] 2.2 Ensure templates render the context required by the spec and provide links between browse, screening, and booking entry pages.
- [x] 2.3 Add templates for home, screening list, booking request errors, and booking success.

## 3. Tests and Verification

- [x] 3.1 Add Django view tests for successful movie list, movie detail, screening detail, and booking entry responses.
- [x] 3.2 Add not found tests for missing movie and screening routes.
- [x] 3.3 Add a booking entry test that verifies a seat from another hall returns not found.
- [x] 3.4 Add URL resolution tests confirming configured booking routes map to the intended view functions.
- [x] 3.5 Add tests for home, screening list, booking request handling, and booking success.
- [x] 3.6 Update README with callable URLs, arguments, and return values.
- [x] 3.7 Run the Django test suite and fix any failures.
