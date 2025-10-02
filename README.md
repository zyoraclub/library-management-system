# Library Management System

A web application for managing book lending in the college library.
Built for CS-304 (Semester 5) mini project.

## Team

| Roll number | Name | Area |
|---|---|---|
| 21CS112 | Meena R | Backend, database |
| 21CS128 | Karthik V | Frontend, templates |
| 21CS145 | Divya N | Testing, documentation |

## What it does

Students can search the catalogue, see which books are available, and view
the books they currently have issued along with due dates. Library staff can
see the full user list. Fines are calculated at a fixed rate per overdue day,
capped so that a forgotten book does not produce an unpayable amount.

## Running it locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env          # then edit .env
export ADMIN_PASSWORD='choose-one'
python setup_db.py
python app.py
```

The application starts on http://localhost:5000

## Running the tests

```bash
pytest
```

Fifteen tests cover fine calculation, date formatting, text truncation, and
the main routes including access control on the admin endpoint.

## Design notes

**Passwords** are stored using Werkzeug's `generate_password_hash`, never in
plain text and never with a bare hash.

**Database queries** use parameter binding throughout. No user input is
concatenated into SQL.

**Configuration** is read from environment variables through `config.py`.
The `.env` file is listed in `.gitignore`; `.env.example` shows the shape
without any real values.

**Access control** is handled by a `require_role` decorator so that admin
routes cannot be reached by an ordinary logged-in student.

## Known limitations

- Book issue and return is not yet implemented through the web interface
- No email or SMS notification for upcoming due dates
- Search covers title and author only, not subject or publisher
- No pagination; results are capped at 50
- Cover image upload planned but not built

## Future work

- Issue and return workflow
- Due date reminders
- Fine payment records
