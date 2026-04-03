# Restaurant API (FastAPI + Tortoise ORM)

A modular REST API for restaurant management featuring JWT authentication and PostgreSQL.

## Tech Stack

- **Framework:** [FastAPI](https://fastapi.tiangolo.com/)
- **ORM:** [Tortoise ORM](https://tortoise.github.io/)
- **Migrations:** [Aerich](https://github.com/long2ice/aerich)
- **Auth:** JWT (PyJWT) + Passlib (Bcrypt)
- **Database:** PostgreSQL

## Getting Started

### 1. Prerequisites

- Python 3.14+
- Pipenv

### 2. Installation

```bash
# Clone the repo
git clone <repo-url>
cd restarent_api

# Install dependencies
pipenv install
```

### 3. Setting up Tortoise

```bash
# Enter the virtual environment
pipenv shell

# Initialize Aerich (only needed once)
aerich init -t app.core.config.TORTOISE_CONFIG

# Create the database and initial tables
aerich init-db
```

### 4. Making DB migrations

```bash
# Generate migration (only if new changes made to models)
aerich migrate

# Migrate the DB
aerich upgrade
```

### 5. Running the development server

```bash
fastapi dev app/main.py
```
