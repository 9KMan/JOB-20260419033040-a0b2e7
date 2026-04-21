# Web-Based Platform for User Input Processing

A Flask-based web platform for collecting, processing, and managing user inputs with PostgreSQL database support.

## Features

- RESTful API for CRUD operations on user inputs
- Support for multiple input types (text, form, file, api)
- PostgreSQL database with SQLAlchemy ORM
- Docker containerization
- Comprehensive test suite
- CORS enabled for cross-origin requests

## Tech Stack

- **Backend**: Flask 3.0, Flask-SQLAlchemy, Flask-Migrate
- **Database**: PostgreSQL 15
- **Container**: Docker, Docker Compose
- **Testing**: pytest, pytest-flask

## Quick Start

### Using Docker Compose

```bash
docker-compose up --build
```

The application will be available at `http://localhost:5000`

### Manual Setup

```bash
pip install -r requirements.txt
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/webinput
python run.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/inputs` | List all inputs |
| GET | `/api/inputs/<id>` | Get single input |
| POST | `/api/inputs` | Create new input |
| PUT | `/api/inputs/<id>` | Update input |
| DELETE | `/api/inputs/<id>` | Delete input |
| GET | `/api/inputs/search?q=&type=&status=` | Search inputs |

## Input Types

- `text` - Text content
- `form` - Form data
- `file` - File upload data
- `api` - API submission

## Running Tests

```bash
pytest tests/
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection string | postgresql://postgres:postgres@localhost:5432/webinput |
| SECRET_KEY | Application secret key | dev-secret-key |
