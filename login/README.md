# AI-Based Personalized Learning and Career Recommendation Platform (Login System)

This project is a **session-based login system** built using **Django built-in authentication** (no JWT).

## Features

- Login using **Username or Email**
- Signup (Student role by default)
- Logout
- Forgot Password (Django built-in password reset views)
- Role handling:
  - **Admin**: `is_staff` or `is_superuser`
  - **Student**: everyone else + `student_profile` auto-created
- MySQL database using **XAMPP / phpMyAdmin**

## Project Structure

- `aiplatform/` - Django project settings/urls
- `accounts/` - login/signup/logout + `StudentProfile`
- `dashboard/` - login-protected dashboard page
- `templates/` - HTML templates
- `static/` - CSS/JS

## MySQL (XAMPP) Setup

1. Start **Apache** and **MySQL** in **XAMPP**.
2. Open phpMyAdmin:
   - `http://localhost/phpmyadmin`
3. Create a database:
   - Name: `aiplatform_db`
4. Confirm your MySQL credentials:
   - Default XAMPP user is `root`
   - Default password is empty (`""`)

The database config is in:
- `aiplatform/settings.py` (edit USER/PASSWORD if needed)

## Installation (Windows)

From the project folder (where `manage.py` exists):

1. Create and activate venv:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run migrations:

```powershell
python manage.py makemigrations
python manage.py migrate
```

4. Create admin user:

```powershell
python manage.py createsuperuser
```

5. Start the server:

```powershell
python manage.py runserver
```

Open:
- Login: `http://127.0.0.1:8000/`
- Dashboard: `http://127.0.0.1:8000/dashboard/`
- Admin Panel: `http://127.0.0.1:8000/admin/`

## Database Tables

After migrations, you will have:

- `auth_user` (Django built-in)
- `student_profile` (OneToOne with `auth_user`)

## Notes

- Passwords are stored in **hashed format** automatically by Django.
- Password reset emails are printed in the terminal because `EMAIL_BACKEND` is set to console for local development.
