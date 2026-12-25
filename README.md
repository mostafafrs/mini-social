# Mini Social

A lightweight social-blogging project built with **Python and Django**. The current version provides user registration and authentication alongside a simple article publishing workflow.

## Features

- Custom user model based on Django's `AbstractUser`
- Unique email address for registered users
- User registration, login and logout
- Password change and password reset pages
- Article listing and detail pages
- Article creation, editing and deletion views
- A page for viewing a user's articles
- SQLite database by default
- Persian (`fa-IR`) project localization
- Environment-based configuration for sensitive settings

> **Project status:** This is an early, minimal version. It currently focuses on accounts and article publishing. Social features such as following, likes, comments, feeds and private messaging are not implemented yet.

## Tech Stack

- Python
- Django 5.2.1 (development environment)
- SQLite
- Bootstrap 5.3.3

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/mostafafrs/mini-social.git
cd mini-social
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

The project uses environment variables for sensitive configuration.

**Windows (PowerShell):**

```powershell
$env:DJANGO_SECRET_KEY = "your-generated-secret-key"
```

**macOS / Linux:**

```bash
export DJANGO_SECRET_KEY="your-generated-secret-key"
```

Generate a new secret key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Never commit your actual secret key to Git.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an admin account (optional)

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in your browser.

## Main Routes

| Route | Description |
|---|---|
| `/` | Article list / home page |
| `/new/` | Article creation page |
| `/detail/<id>` | Article details |
| `/edit/<id>` | Article editing page |
| `/delete/<id>` | Article deletion page |
| `/my/` | My articles page |
| `/accounts/register/` | User registration |
| `/accounts/login/` | Login |
| `/accounts/logout/` | Logout (POST) |
| `/accounts/password_change/` | Change password |
| `/accounts/password_reset/` | Password reset request |
| `/admin/` | Django administration |

## Project Structure

```text
mini-social/
├── MyProject/       # Django project settings and URL configuration
├── Users/           # Custom user model, registration form and views
├── home/            # Article model, views and routes
├── templates/       # HTML templates
│   ├── blog/
│   └── registration/
├── static/          # CSS and other static assets
├── manage.py
└── requirements.txt
```

## Security and Configuration

The project uses the following security-related settings:

- `SECRET_KEY` is loaded from the `DJANGO_SECRET_KEY` environment variable.
- `DEBUG` is disabled (`False`).
- `ALLOWED_HOSTS` is configured to allow local development hosts by default.

For production deployment:

- Generate and configure a unique secret key.
- Set `DEBUG = False`.
- Configure `ALLOWED_HOSTS` with your actual domain names.
- Use HTTPS and configure secure cookies.
- Keep environment variables and credentials out of version control.
- Review authentication and article-level permissions before public deployment.

## Development Notes

- The custom user model is `Users.CustomUser`.
- The default database is SQLite (`db.sqlite3`).
- Password-reset emails are printed to the console in the current development configuration.
- The project is still under development and has not yet been prepared as a complete production-ready social network.

## Contributing

Issues and pull requests are welcome. For substantial changes, consider opening an issue first to discuss the proposed improvement.

## License

No license has been specified yet. Unless a license is added to this repository, the source code is not automatically granted an open-source license.
