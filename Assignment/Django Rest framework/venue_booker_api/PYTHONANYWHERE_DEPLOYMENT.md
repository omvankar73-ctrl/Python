# PythonAnywhere deployment checklist

This project is prepared for a manual Django WSGI deployment. Replace placeholders below with the repository URL, PythonAnywhere username, and domain from your accounts; none are assumed here.

## 1. Create the account and clone the repository

Create or sign in to your PythonAnywhere account. Open a Bash console, then clone the existing `venue_booker_api` GitHub repository using its HTTPS or SSH URL:

```bash
git clone <repository-url>
cd <cloned-project-directory>
```

The directory should contain `manage.py` and `requirements.txt`.

## 2. Create an environment and install packages

Choose a Python version available on PythonAnywhere and use the same version for the web app and virtual environment. For example:

```bash
mkvirtualenv venue-booker-api --python=python3.13
pip install -r requirements.txt
```

If the Web tab uses a different Python version, recreate the environment with that version. In the Web tab, set the virtualenv to the full environment path (or its virtualenvwrapper name).

## 3. Configure production environment values

Create a server-side `.env` in the project directory. It is excluded by `.gitignore`; do not commit it. Set:

```dotenv
DJANGO_SETTINGS_MODULE=venue_booker_api.settings_production
DJANGO_SECRET_KEY=<new-random-secret>
DJANGO_ALLOWED_HOSTS=<your-actual-domain>
DJANGO_CSRF_TRUSTED_ORIGINS=https://<your-actual-domain>
OPENWEATHER_API_KEY=
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_PHONE_NUMBER=
VERIFIED_RECIPIENT_NUMBER=
```

Set `DJANGO_ALLOWED_HOSTS` to the actual PythonAnywhere domain shown in your account. Leave optional API and SMS values empty until configured. Only use the Twilio number that you have verified for your own account. Keep the `.env` file private.

For shell commands, load the variables before running management commands:

```bash
set -a
source .env
set +a
```

## 4. Create the web app and configure WSGI

In the Web tab, add a web app using **Manual configuration** and the same Python version as the virtualenv. Open the WSGI configuration file linked from that tab and set it up like this, replacing only the path placeholder:

```python
import os
import sys
from dotenv import load_dotenv

project_home = "/home/<your-username>/<project-directory>"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

load_dotenv(os.path.join(project_home, ".env"))
os.environ["DJANGO_SETTINGS_MODULE"] = "venue_booker_api.settings_production"

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

The WSGI file linked from the Web tab is the one PythonAnywhere uses for the web app. The repository's `venue_booker_api/wsgi.py` remains the local development entry point.

## 5. Run Django setup commands

In a Bash console with the virtualenv active and `.env` loaded, run:

```bash
python manage.py check --deploy --settings=venue_booker_api.settings_production
python manage.py migrate --settings=venue_booker_api.settings_production
python manage.py collectstatic --noinput --settings=venue_booker_api.settings_production
python manage.py createsuperuser --settings=venue_booker_api.settings_production
```

Create the server superuser interactively and keep its password private.

## 6. Map static files and reload

In the Web tab's Static files section, map URL `/static/` to the full path of the project's `staticfiles` directory (the same directory as `STATIC_ROOT`). Save the mapping, then reload the web app. PythonAnywhere's Django instructions require setting `STATIC_ROOT`, running `collectstatic`, and mapping `STATIC_URL` to that directory. [Django static files on PythonAnywhere](https://help.pythonanywhere.com/pages/DjangoStaticFiles)

After reload, visit the actual domain from the account and inspect the web app error log if it does not start. This project has not been deployed or verified on a PythonAnywhere account.

## 7. Postman checks after deployment

Use the actual domain from the PythonAnywhere account:

1. POST `/api/token/` with valid credentials and copy the returned token.
2. GET `/api/v1/venues/` with `Authorization: Token <key>`; expect 200.
3. GET `/api/v1/venues/` without a token; expect 401 with the configured error envelope.
4. GET `/api/v3/venues/`; expect 404 with the configured error envelope.

Do not test the weather, GitHub, Django-to-FastAPI price hint, or Twilio SMS endpoints on the live deployment, as requested. Test those integrations locally instead.
