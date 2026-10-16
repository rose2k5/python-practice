# School Attendance Management System

This project is a Django attendance platform for schools. Attendance is stored per student and date with separate morning and afternoon sessions. Verification state, signatures, corrections, reopening, and audit history are stored as database records.

## Current foundation

- Custom `accounts.User` model with administrator, teacher, supervisor, and student roles.
- Departments, classes, students, attendance records, verification records, and audit logs.
- Database uniqueness prevents duplicate attendance for one student, class, and date.
- Daily and weekly percentages are calculated from session records.
- Late and Excused treatment is configurable with `SchoolSetting` and environment defaults.
- Django admin lists and filters the core attendance records.

## Setup

```bash
python -m venv venv
```

Activate the environment:

```bash
# Linux/macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

Install dependencies and configure local settings:

```bash
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/admin/` to manage initial data. Run tests with:

```bash
python manage.py test
```

For production, set a real `SECRET_KEY`, set `DEBUG=False`, configure `ALLOWED_HOSTS`, and provide a PostgreSQL database configuration through environment variables.