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

Useful Commands
---------------

```bash
uv run python manage.py check
uv run python manage.py makemigrations --check
uv run python manage.py test
uv run black .
uv run pylint main.py
```
