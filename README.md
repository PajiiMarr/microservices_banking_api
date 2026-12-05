# SmartBank API

**A Modular Microservices Banking API with Fraud Detection and Rate Limiting**

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![Tests](https://img.shields.io/badge/Tests-Pytest-green?logo=pytest&logoColor=white)](https://pytest.org/)

SmartBank API is a modular banking backend developed as a practical implementation of the architectural improvements identified during the **BCG Platinion IT Architecture Job Simulation** on Forage.

The project demonstrates how a traditional monolithic banking system can evolve toward a more modular, secure, and maintainable architecture. It provides account management, fund transfers, transaction monitoring, fraud flagging, and API rate limiting.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [API Reference](#api-reference)
- [Example Requests](#example-requests)
- [Testing](#testing)
- [Architectural Decisions](#architectural-decisions)
- [Future Improvements](#future-improvements)
- [Project Background](#project-background)

---

## Overview

The project addresses several architectural weaknesses identified in SmartBank's legacy banking environment.

| Identified Challenge | Implemented Solution |
|---|---|
| Tightly coupled monolithic architecture | Modular account and transfer route modules |
| Limited transaction monitoring | Automated fraud flagging for large transfers |
| Vulnerability to excessive API requests | IP-based rate limiting using SlowAPI |
| Limited transaction traceability | Persistent transaction records with timestamps and fraud flags |
| Complex local deployment | Docker Compose-based application setup |

**Project Objective:** Demonstrate a practical transition toward a modular banking architecture while introducing foundational security, transaction monitoring, and deployment practices.

## Key Features

### Modular API Design
- Separate account management and transfer modules.
- Organized application layers for routes, models, schemas, and middleware.
- Easier maintenance and extension of individual capabilities.

### Transaction Processing
- Retrieve account information and balances.
- Transfer funds between accounts.
- Validate available account balances.
- Persist transaction records in the database.

### Fraud Detection
- Configurable transaction threshold.
- Automatically flags transfers exceeding the configured threshold.
- Stores fraud flags alongside transaction records.

### API Security
- Rate limiting through SlowAPI.
- Default limit of 5 requests per minute per IP address.
- Helps mitigate excessive requests and basic API abuse.

### Containerized Deployment
- Dockerized application environment.
- PostgreSQL database integration.
- SQLite fallback for local development.
- Simplified deployment using Docker Compose.

---

## Architecture

The application follows a modular backend architecture that separates request handling, security controls, business logic, and data persistence.

```text
                  ┌──────────────────┐
                  │      Client      │
                  └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │   FastAPI App    │
                  │   Entry Point    │
                  └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │   SlowAPI        │
                  │   Rate Limiting  │
                  └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │ Fraud Detection  │
                  │    Middleware    │
                  └────────┬─────────┘
                           │
             ┌─────────────▼─────────────┐
             │       API Routes         │
             ├─────────────┬─────────────┤
             │   Accounts  │  Transfers  │
             └─────────────┴─────────────┘
                           │
                  ┌────────▼─────────┐
                  │   SQLAlchemy     │
                  │   ORM Layer      │
                  └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │    Database      │
                  │ PostgreSQL /     │
                  │ SQLite           │
                  └──────────────────┘
```

**Request flow:**
1. The client sends an HTTP request.
2. FastAPI routes the request to the appropriate endpoint.
3. Rate limiting controls excessive requests.
4. Fraud detection evaluates applicable transactions.
5. SQLAlchemy handles database operations.
6. The API returns the corresponding response.

> **Architecture note:** This implementation uses modular application components within one FastAPI deployment. It demonstrates modular architecture principles but is not yet a collection of independently deployed microservices.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Backend programming language |
| FastAPI | REST API framework |
| SQLAlchemy 2.0 | Database ORM |
| PostgreSQL 16 | Relational database |
| SQLite | Local development database |
| Pydantic | Request and response validation |
| SlowAPI | API rate limiting |
| Pytest | Automated testing |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |

---

## Project Structure

```text
smartbank-api/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   │
│   ├── middleware/
│   │   └── fraud_check.py
│   │
│   ├── routes/
│   │   ├── accounts.py
│   │   └── transfers.py
│   │
│   └── seed.py
│
├── tests/
│   ├── test_accounts.py
│   └── test_transfers.py
│
├── postman/
│   └── smartbank_collection.json
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

---

## Getting Started

### Prerequisites

Make sure the following tools are installed:

- Python 3.11 or later
- pip
- Git
- Docker Desktop (optional, for containerized deployment)

### Option 1: Local Development (SQLite)

**1. Clone the repository**

```bash
git clone <YOUR_REPOSITORY_URL>
cd smartbank-api
```

**2. Create a virtual environment**

```bash
python3 -m venv venv
```

**3. Activate the environment**

macOS / Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Initialize the database**

```bash
python -m app.seed
```

**6. Start the development server**

```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at:

- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Option 2: Docker Deployment (PostgreSQL)

**1. Configure environment variables**

```bash
cp .env.example .env
```

**2. Build and start the containers**

```bash
docker-compose up --build -d
```

**3. Initialize the database**

```bash
docker-compose exec api python -m app.seed
```

**4. Access the application**

- API: http://localhost:8000
- PostgreSQL: localhost:5432

Default database credentials:

| Setting | Value |
|---|---|
| Database | smartbank |
| Username | smartbank |
| Password | smartbank |
| Port | 5432 |

**Stop the containers:**

```bash
docker-compose down
```

To remove containers and persistent database volumes:

```bash
docker-compose down -v
```

---

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API availability |
| GET | `/accounts/{id}` | Retrieve account information |
| POST | `/transfer` | Transfer funds between accounts |

### Interactive API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## Example Requests

### 1. Retrieve an Account

**Request**

```http
GET /accounts/1
```

**cURL**

```bash
curl http://localhost:8000/accounts/1
```

**Example Response**

```json
{
  "id": 1,
  "owner": "Alice",
  "balance": 50000.0
}
```

### 2. Transfer Funds

**Request**

```http
POST /transfer
```

**cURL**

```bash
curl -X POST http://localhost:8000/transfer \
  -H "Content-Type: application/json" \
  -d '{
    "from_account": 1,
    "to_account": 2,
    "amount": 500
  }'
```

**Example Response**

```json
{
  "transaction_id": 1,
  "status": "completed",
  "flagged": false
}
```

### 3. Trigger Fraud Detection

Transfers exceeding the configured fraud threshold are flagged.

**cURL**

```bash
curl -X POST http://localhost:8000/transfer \
  -H "Content-Type: application/json" \
  -d '{
    "from_account": 1,
    "to_account": 2,
    "amount": 20000
  }'
```

**Example Response**

```json
{
  "transaction_id": 2,
  "status": "flagged",
  "flagged": true
}
```

---

## Environment Configuration

Application settings are managed through environment variables.

Copy the example configuration:

```bash
cp .env.example .env
```

| Variable | Default Value | Description |
|---|---|---|
| `DATABASE_URL` | `sqlite:///./smartbank.db` | Database connection string |
| `FRAUD_THRESHOLD` | `10000` | Transaction amount threshold for fraud flagging |

Update the `.env` file according to your environment.

---

## Testing

The project uses Pytest for automated API and transaction testing.

**Run the test suite:**

```bash
pytest -v
```

**Current test coverage includes:**

| Test Scenario | Expected Behavior |
|---|---|
| Retrieve existing account | Returns account information |
| Retrieve nonexistent account | Returns HTTP 404 |
| Successful transfer | Updates account balances |
| Large transaction | Flags the transaction |
| Insufficient funds | Rejects the transfer with HTTP 400 |

Expected result based on the current test suite:

```text
5 passed
```

---

## Architectural Decisions

| Decision | Rationale |
|---|---|
| Modular route organization | Separates account and transfer responsibilities and improves maintainability. |
| Dedicated fraud detection module | Isolates transaction monitoring logic for easier future integration with external fraud detection services. |
| API rate limiting | Introduces a basic protection layer against excessive API requests. |
| SQLAlchemy ORM | Separates database operations from API request handling. |
| PostgreSQL with SQLite fallback | Supports a realistic relational database environment while keeping local development simple. |
| Docker Compose | Simplifies application deployment and database orchestration. |

These decisions reflect the project's goal of applying modularity, security, maintainability, and deployment efficiency to a banking backend.

---

## Future Improvements

The following enhancements are potential next steps toward a more production-ready banking platform.

- [ ] **Authentication and Authorization** — Implement JWT authentication and role-based access control.
- [ ] **Advanced Fraud Detection** — Integrate a dedicated fraud scoring service or machine learning model.
- [ ] **Idempotent Transactions** — Introduce idempotency keys to prevent duplicate transfer processing.
- [ ] **Independent Microservices** — Separate account and transfer modules into independently deployable services.
- [ ] **Event-Driven Architecture** — Introduce Apache Kafka or a message broker for asynchronous transaction events.
- [ ] **Observability** — Integrate Prometheus and Grafana for application monitoring.
- [ ] **Automated Deployment** — Implement CI/CD pipelines for testing and deployment.

---

## Project Background

**BCG Platinion IT Architecture Job Simulation — Forage**

This project was developed as a technical implementation inspired by the SmartBank business scenario presented in the BCG Platinion IT Architecture Virtual Experience.

The simulation involved evaluating a legacy banking architecture, identifying critical technology pain points, prioritizing architectural improvements, designing a future-state architecture, and preparing a transformation roadmap.

This repository translates selected architectural recommendations into a working backend application.

**Program:** BCG Platinion IT Architecture Job Simulation  
**Platform:** Forage  
**Completion Date:** December 5, 2026  
**Participant:** Mar Manon-og

---

<p align="center">
  <b>SmartBank API</b><br>
  Building a more modular, secure, and maintainable banking backend.
</p>