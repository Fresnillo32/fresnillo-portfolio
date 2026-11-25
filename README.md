# Akira O. Fresnillo — Portfolio

A responsive Django portfolio based on the supplied design. The contact form validates and stores submissions in SQLite; messages can be reviewed in Django admin.

> Django 5.0.4 is pinned as requested, but the Django 5.0 release series is no longer security-supported. Upgrade to a supported Django release before deploying a public site.

## Run locally

Use Python 3.10, 3.11, or 3.12 with the requested Django 5.0.4. From this directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Contact submissions appear at `/admin/` after signing in.

For production, set `DJANGO_DEBUG=false`, a unique `DJANGO_SECRET_KEY`, and `DJANGO_ALLOWED_HOSTS` (comma-separated hostnames). Set `DJANGO_CSRF_TRUSTED_ORIGINS` to the full HTTPS origin(s) if required by the deployment.

## Deploy on PythonAnywhere

1. Create a PythonAnywhere web app using Python 3.10 or newer and clone/upload this project into your home directory.
2. In a Bash console, create and populate a virtual environment using the Python version selected for the web app:

   ```bash
   cd ~/fresnillo-portfolio
   mkvirtualenv --python=/usr/bin/python3.10 fresnillo-venv
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```

3. In the Web tab, set the virtualenv path to `~/.virtualenvs/fresnillo-venv` and configure the WSGI file to import the project:

   ```python
   import os
   import sys

   project_home = "/home/YOUR_USERNAME/fresnillo-portfolio"
   if project_home not in sys.path:
       sys.path.insert(0, project_home)

   os.environ.setdefault("DJANGO_SETTINGS_MODULE", "fresnillo.settings")
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

4. In the Web tab's environment variables, set `DJANGO_DEBUG=false`, `DJANGO_SECRET_KEY` to a long random secret, and `DJANGO_ALLOWED_HOSTS` to your PythonAnywhere hostname. Add `DJANGO_CSRF_TRUSTED_ORIGINS=https://YOUR_USERNAME.pythonanywhere.com` if Django requires that origin for HTTPS POSTs.
5. Add a static-files mapping from URL `/static/` to the project's `staticfiles` directory, then reload the web app. Re-run migrations and `collectstatic` after relevant updates.

Replace `YOUR_USERNAME` and the project path with your account's actual values. Keep the secret out of source control.
