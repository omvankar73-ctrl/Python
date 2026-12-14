# Suraksha Vaccination Centre API

A Django REST Framework API for the M5-A1 vaccination booking case study. It uses SQLite, DRF token authentication, and no frontend or external services.

## Features

- Slots with date ordering, type filtering, seat ordering, pagination, and live available-seat counts.
- Public booking creation with server-calculated Decimal pricing, home visit fee, and travel discount.
- Staff-only booking management and revenue summary.
- Cancellation returns seats and removes the booking from revenue totals.
- Token authentication, structured API errors, and an importable Postman collection.

## Windows installation

Run these commands in this project folder using PowerShell:

```powershell
py -3 -m venv venv
venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set a private `SECRET_KEY`. Django does not load `.env` files automatically in this project; set variables in the shell or your hosting environment. For local development, PowerShell commands are:

```powershell
$env:SECRET_KEY = "your-private-long-random-secret"
$env:DEBUG = "True"
$env:ALLOWED_HOSTS = "localhost,127.0.0.1"
```

`DEBUG` defaults to `False`; `ALLOWED_HOSTS` defaults to localhost and 127.0.0.1. Add your PythonAnywhere hostname to `ALLOWED_HOSTS` there.

## Database, seed, and staff account

```powershell
python manage.py makemigrations vaccination
python manage.py migrate
python manage.py seed_data
python manage.py set_staff_password
```

The seed command creates or updates slots with IDs 1–6 and creates an inactive-password `staff_demo` staff account if it does not exist. It never creates bookings. Set a password interactively with `set_staff_password`, or set `STAFF_DEMO_PASSWORD` in the environment before `seed_data` or `set_staff_password`. Do not put a real password in source control.

The seed command is safe to run again against the intended fresh assessment database. It updates the six known slot IDs to the assessment values. Do not run it against a database where those IDs represent different user data.

## Start the server

```powershell
python manage.py runserver
```

The local API base is `http://127.0.0.1:8000`.

## API endpoints

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/api/v1/slots/` | Public | List slots; 3 per page |
| GET | `/api/v1/slots/<id>/` | Public | Retrieve a slot |
| POST, PUT, PATCH, DELETE | `/api/v1/slots/` or `/api/v1/slots/<id>/` | Staff | Manage slots |
| POST | `/api/v1/bookings/` | Public | Create a booking |
| GET | `/api/v1/bookings/` | Staff | List bookings |
| GET, PUT, PATCH, DELETE | `/api/v1/bookings/<id>/` | Staff | Retrieve/manage a booking; PATCH status to `cancelled` to cancel |
| GET | `/api/v1/summary/` | Staff | Revenue totals by vaccine type |
| POST | `/api/token/` | Public credentials | Obtain a DRF token |
| `/admin/` | Staff | Django admin |

Slot listing supports `?page=2`, `?type=2`, `?ordering=-seats`, and `?ordering=date`. Booking amounts and seat counts are server-generated/read-only. Phone numbers must be exactly 10 digits. Each booking is limited to four people.

## Authentication

POST JSON credentials to `/api/token/`:

```json
{"username":"staff_demo","password":"your-set-password"}
```

Send the returned token on staff endpoints as `Authorization: Token <token>`. Public slot reads and booking creation do not need a token. Staff permissions use Django's `is_staff` flag.

SQLite accepts `transaction.atomic()` for booking creation, but `select_for_update()` does not provide row-level locking on SQLite. SQLite serializes writes at the database level; for a high-concurrency production booking service, use a database with row locks such as PostgreSQL.

## Postman assessment sequence

Import `postman/Suraksha_API.postman_collection.json`. Set `base_url` and `staff_password` collection variables, then run requests from Q1 through Q11 in order. The Q9 folder first asserts that anonymous booking listing returns 401, then obtains and saves the staff token, then checks authenticated listing. Q4 creates booking ID 2 on the seeded database; Q10 cancels it and verifies that slot 2 has five seats left. Q11 checks the expected Rs. 8,550 revenue after cancellation. Re-seed/reset the database before repeating the complete sequence.

## Tests and checks

```powershell
python manage.py check
python manage.py test vaccination
```

The automated tests cover pricing, quantity/capacity validation, invalid phones, cancellation seat release, token and staff permissions, summary calculations, error formatting, pagination, filtering, and ordering.

## Manual PythonAnywhere deployment

Deployment is intentionally not performed by this project setup. To deploy it yourself:

1. Create a PythonAnywhere account and a new Python web app using a supported Python version.
2. Upload or clone this project into your PythonAnywhere home directory. Keep the `suraksha`, `vaccination`, `manage.py`, and `requirements.txt` paths together.
3. In a Bash console, create/activate a virtual environment and install dependencies with `pip install -r requirements.txt`.
4. Set `SECRET_KEY` to a newly generated private value in your WSGI environment or shell startup configuration. Set `DEBUG=False` and `ALLOWED_HOSTS` to your exact `yourusername.pythonanywhere.com` hostname.
5. In the Web tab, set the virtualenv path. Edit the WSGI file to add the project directory to `sys.path`, set `DJANGO_SETTINGS_MODULE` to `suraksha.settings`, and expose `get_wsgi_application()` as `application`.
6. In a console using the project virtualenv, run `python manage.py migrate`, `python manage.py seed_data`, and `python manage.py set_staff_password`. Set the staff password privately.
7. Add the hostname to `ALLOWED_HOSTS`, configure the static files mapping for `/static/` to the project's collected static directory if needed, run `python manage.py collectstatic`, and reload the web app from the Web tab.
8. Test the public slot and booking endpoints and obtain a staff token through `/api/token/`. Keep environment secrets out of GitHub and uploaded source files.

PythonAnywhere dashboard labels and supported Python versions can change; follow the current Web tab guidance for the account when configuring the WSGI file and virtualenv.
