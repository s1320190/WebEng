Movie Theater Booking System
============================

This project contains the initial runnable Django database schema for a movie theater booking system.

Database Design
---------------

- `Movie`: predefined movies that can be assigned to screenings. Movie titles are unique and the string representation is the title.
- `Hall`: movie halls in the theater. Hall names are unique and used in string representations.
- `Seat`: physical seats in a hall with `row`, `number`, and `seat_type`. The database enforces one seat per `hall`, `row`, and `number`.
- `Screening`: connects a movie, hall, date, and start time. The database enforces one screening per `hall`, `date`, and `start_time`.
- `Booking`: reserves one seat for one screening. It can reference Django's built-in user model for registered users or store a `guest_name` for guest bookings.

Validation And Constraints
--------------------------

- Double-booking is prevented by a unique database constraint on each `Booking` `screening` and `seat` pair.
- A booking must have either a registered user or a guest name.
- A booked seat must belong to the same hall as the selected screening.
- Booking validation only allows screenings from the current local date through the next 14 days.

Admin
-----

`Movie`, `Hall`, `Seat`, `Screening`, and `Booking` are registered with Django admin.

Callable URLs
-------------

| URL | View name | Method | Arguments | Return value |
| --- | --- | --- | --- | --- |
| `/` | `bookings:home` | GET | None | HTML home page with links to movies and screenings. |
| `/movies/` | `bookings:movie_list` | GET | None | HTML page listing all movies. |
| `/movies/<movie_id>/` | `bookings:movie_detail` | GET | `movie_id`: `Movie.id` | HTML page for one movie and its screenings, or 404 if the movie does not exist. |
| `/screenings/` | `bookings:screening_list` | GET | None | HTML page listing all screenings. |
| `/screenings/<screening_id>/` | `bookings:screening_detail` | GET | `screening_id`: `Screening.id` | HTML page for one screening with seats and booked-seat state, or 404 if the screening does not exist. |
| `/screenings/<screening_id>/seats/<seat_id>/book/` | `bookings:booking_form` | GET | `screening_id`: `Screening.id`; `seat_id`: `Seat.id` | HTML booking form for the selected screening and seat, or 404 if the seat is not in the screening hall. |
| `/screenings/<screening_id>/seats/<seat_id>/book/request/` | `bookings:booking_request` | POST | `screening_id`: `Screening.id`; `seat_id`: `Seat.id`; form field `guest_name` | Redirects to booking success after creating a `Booking`; returns the form with status 400 when validation fails; returns 404 if the seat is not in the screening hall. |
| `/bookings/<booking_id>/success/` | `bookings:booking_success` | GET | `booking_id`: `Booking.id` | HTML confirmation page for the booking, or 404 if the booking does not exist. |

Useful Commands
---------------

```bash
uv run python manage.py check
uv run python manage.py makemigrations --check
uv run python manage.py test
uv run black .
uv run pylint main.py
```

## Deployment

This project is prepared for production deployment.

### Hosting
- Render

### Application Server
- Gunicorn

### Static Files
- WhiteNoise

### Database
- SQLite for local development
- PostgreSQL for production (via DATABASE_URL)

### Build Commands

```bash
pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate
```

### Run

```bash
gunicorn webeng.wsgi:application
```

### Environment Variables

- SECRET_KEY
- DEBUG
- ALLOWED_HOSTS
- DATABASE_URL (production)