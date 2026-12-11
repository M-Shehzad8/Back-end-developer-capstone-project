# Little Lemon - Django REST API Capstone

## Project overview

Little Lemon is a Django + Django REST Framework application for table
bookings. It serves static HTML pages with Django templates and exposes a
full REST API backed by a MySQL database.

Features:

- Menu API and bookings API (GET, POST, PUT, PATCH, DELETE)
- User registration with token authentication
- Static HTML pages: home, menu, bookings, registration and login
- Django admin for managing menu items, bookings and registrations
- Automated unit/API tests

## API paths (test these with Insomnia)

| Method | Path | Auth required | Description |
| --- | --- | --- | --- |
| GET | `/api/menu-items/` | No | List all menu items |
| POST | `/api/menu-items/` | Token | Create a menu item |
| GET | `/api/menu-items/<id>/` | No | Retrieve a menu item |
| PUT / PATCH | `/api/menu-items/<id>/` | Token | Update a menu item |
| DELETE | `/api/menu-items/<id>/` | Token | Delete a menu item |
| GET | `/api/bookings/` | No | List all table bookings |
| POST | `/api/bookings/` | Token | Create a booking for the logged-in user |
| GET | `/api/bookings/<id>/` | No | Retrieve a booking |
| PUT / PATCH | `/api/bookings/<id>/` | Token | Update a booking |
| DELETE | `/api/bookings/<id>/` | Token | Delete a booking |
| POST | `/api/registration/` | No | Register a user (returns a token) |
| POST | `/api/registration/login/` | No | Log in and return a token |
| POST | `/api/registration/logout/` | Token | Delete the current token |
| POST | `/api/api-token-auth/` | No | Standard DRF token endpoint |
| GET | `/api/auth/login/` | No | Browsable API login |

HTML pages: `/`, `/menu/`, `/bookings/`, `/register/`, `/login/`, `/admin/`.

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create the MySQL database:

   ```sql
   CREATE DATABASE littlelemon_db CHARACTER SET utf8mb4;
   ```

   The default connection settings are in
   `littlelemon/settings.py` (database `littlelemon_db`, user `root`,
   password `password123`, host `localhost`, port `3306`). Override them with
   environment variables if needed:

   ```text
   DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
   ```

4. Apply the migrations (this also seeds sample menu items):

   ```bash
   python manage.py migrate
   ```

5. Create an admin user (optional):

   ```bash
   python manage.py createsuperuser
   ```

6. Start the server:

   ```bash
   python manage.py runserver
   ```

   Visit <http://127.0.0.1:8000/> for the website or
   <http://127.0.0.1:8000/api/menu-items/> for the browsable API.

> No MySQL server available? Set `DB_ENGINE=sqlite3` before running the
> commands to use a local SQLite database instead. MySQL remains the default.

## Testing with Insomnia

1. Register a user:

   ```http
   POST http://127.0.0.1:8000/api/registration/
   Content-Type: application/json

   {"username": "jane", "email": "jane@example.com", "password": "secret123"}
   ```

   The response contains a `token`:

   ```json
   {"message": "User registered successfully.", "user": {...}, "token": "abc123..."}
   ```

2. For every write request add the header:

   ```text
   Authorization: Token abc123...
   ```

3. Create a booking:

   ```http
   POST http://127.0.0.1:8000/api/bookings/
   Authorization: Token abc123...
   Content-Type: application/json

   {
     "table_number": 5,
     "no_of_guests": 2,
     "booking_date": "2026-07-01T18:00:00Z",
     "total_amount": "45.50"
   }
   ```

   The customer is taken from the token, so no user id is needed.

4. You can also obtain a token with
   `POST /api/api-token-auth/` using `{"username": "...", "password": "..."}`.

## Running the tests

```bash
python manage.py test
```

Expected result: all tests pass (`OK`). The suite covers the models, menu CRUD,
booking CRUD and permissions, registration/login/logout, token authentication
and the static HTML pages.

## Project structure

```text
littlelemon/
├── littlelemon/      # Project settings, URLs, tests
├── menu/             # MenuItem model, serializer, viewset, tests
├── bookings/         # Booking model, serializer, viewset, tests
├── registration/     # Registration/login/logout API, tests
├── templates/        # Django-served HTML pages
├── static/           # CSS and JavaScript
├── manage.py
├── requirements.txt
└── Readme.txt
```
