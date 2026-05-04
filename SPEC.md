# SPEC.md — Web-Based Platform for User Input Processing

## 1. Project Overview

**Project:** Web-Based Platform for User Input Processing
**Job ID:** JOB-20260419033040-a0b2e7
**Tier:** MICRO
**Stack:** Flask 3.0 + SQLAlchemy 2.0 + Marshmallow + PostgreSQL + Gunicorn + Docker
**Repository:** https://github.com/9KMan/JOB-20260419033040-a0b2e7

Flask-based web platform for collecting, processing, and managing user inputs (text, form, file, API) with PostgreSQL database support and Marshmallow serialization.

---

## 2. Tech Stack

| Layer       | Technology                                  |
|------------|---------------------------------------------|
| Backend    | Flask 3.0, Flask-SQLAlchemy 3.1          |
| ORM        | SQLAlchemy 2.0                             |
| Serializ.  | Marshmallow 3.20                           |
| Database   | PostgreSQL 15                               |
| Migrations | Flask-Migrate (Alembic)                    |
| Server     | Gunicorn                                   |
| Frontend   | HTML templates + static assets             |
| Testing    | pytest, pytest-flask                       |
| DevOps     | Docker, Docker Compose                     |

---

## 3. Models

### UserInput
- id, type (text/form/file/api), content, metadata (JSON), status, submitted_at, processed_at, created_at

---

## 4. API Endpoints

- GET /inputs → list all inputs
- GET /inputs/<id> → get single input
- POST /inputs → create input
- PUT /inputs/<id> → update input
- DELETE /inputs/<id> → delete input
- GET /health → health check

---

## 5. File Structure

JOB-20260419033040-a0b2e7/
├── README.md
├── Dockerfile
├── docker-compose.yml   Flask + PostgreSQL
├── requirements.txt     Flask, SQLAlchemy, Marshmallow, pytest
├── config.py           Config class (dev/prod/test)
├── run.py             app.run() entry point
├── app/
│   ├── __init__.py    create_app()
│   ├── models/
│   │   └── __init__.py  UserInput SQLAlchemy model + to_dict()
│   └── routes/
│       └── __init__.py  API blueprint routes
└── tests/
    ├── conftest.py
    └── test_api.py
