# IoT Security Pipeline

A containerized end-to-end IoT data ingestion and monitoring pipeline built with a security-first approach.

## Architecture

Mock Sensor → FastAPI → InfluxDB → Grafana
     ↓
Prometheus
    
## Tech Stack

| Component | Technology |
|---|---|
| Mock Sensor | Python |
| API | FastAPI + Uvicorn |
| Database | InfluxDB 2.7 |
| Visualization | Grafana 10.2 |
| Monitoring | Prometheus |
| Containerization | Docker + Docker Compose |
| CI/CD | GitHub Actions |
| Security | Cosign (image signing) |

## Getting Started

### Prerequisites
- Docker
- Docker Compose

### Run the project

```bash
git clone https://github.com/razher1/iot-security-pipeline.git
cd iot-security-pipeline
docker compose up -d --build
```

### Access the services

| Service | URL |
|---|---|
| FastAPI | http://localhost:8000 |
| InfluxDB | http://localhost:8086 |
| Grafana | http://localhost:3000 |
| Prometheus | http://localhost:9090 |

## Project Structure

iot-security-pipeline/
├── sensor/
│   └── mock_sensor.py       # Simulates IoT device
├── api/
│   ├── main.py              # FastAPI application
│   └── models.py            # Pydantic data models
├── monitoring/
│   └── prometheus.yml       # Prometheus scrape config
├── .github/
│   └── workflows/
│       └── ci.yml           # GitHub Actions CI pipeline
├── Dockerfile               # API container blueprint
├── docker-compose.yml       # All services definition
└── requirements.txt         # Python dependencies

## Components

**Mock Sensor** — Generates random temperature and humidity readings every 5 seconds and sends them to the API via HTTP POST.

**FastAPI** — Receives and validates incoming sensor data using Pydantic models, saves it to InfluxDB, and exposes Prometheus metrics at `/metrics`.

**InfluxDB** — Time-series database that stores all sensor readings.

**Grafana** — Real-time dashboard visualizing temperature and humidity data from InfluxDB.

**Prometheus** — Scrapes the API `/metrics` endpoint every 15 seconds to monitor request counts and response times.

**GitHub Actions** — CI pipeline that runs on every push to main, installs dependencies, runs tests, and builds the Docker image.

## Default Credentials

| Service | Username | Password |
|---|---|---|
| InfluxDB | admin | admin123 |
| Grafana | admin | admin123 |
