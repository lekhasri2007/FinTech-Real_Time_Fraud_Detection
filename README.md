# SentinelStream

SentinelStream is a real-time fraud detection engine built with FastAPI, PostgreSQL, and Redis. It provides a `/transaction` endpoint for ingesting transactions and evaluating fraud risk dynamically in real-time.

## Features
- **Real-time Evaluation:** Fast response times using async execution.
- **Rule Engine:** Pluggable rules for evaluating anomalies like high amounts, fast velocities, and blacklisted merchants.
- **Rate Limiting:** Protects endpoints from abuse using `FastAPI-Limiter`.
- **Database:** Persistent structured storage via PostgreSQL (AsyncIO).
- **Dockerized:** Instant setup using `docker-compose`.

## Getting Started

### Prerequisites
- Docker & Docker Compose

### Run the Application
```bash
# Start the stack
docker-compose up -d --build
```
The API will be available at `http://localhost:8000`. You can view the OpenAPI documentation at `http://localhost:8000/docs`.

### Load Testing
To run Locust for load testing (Ensure `locust` is installed via `pip install locust`):
```bash
locust -f locustfile.py
```
Open `http://localhost:8089` and set the target to `http://localhost:8000`. Set the number of users to simulate 100 RPS.

## CI/CD
This project includes a `.github/workflows/ci.yml` pipeline that sets up PostgreSQL and Redis, and automatically executes `pytest` tests on all pushes to `main`.
