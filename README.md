# Log Monitoring & Anomaly Detection System

## Overview

This project is a simplified enterprise-style system for collecting, processing, and analyzing logs in real time. It simulates how modern IT systems monitor application health and detect anomalies.

The system ingests logs, stores them in a database, analyzes their patterns, and raises alerts when abnormal behavior (such as a spike in errors) is detected.

---

## Features

* REST API built with FastAPI
* Log ingestion (`POST /logs`)
* Log retrieval (`GET /logs`)
* SQLite database storage
* Log level analysis (INFO, WARNING, ERROR)
* Basic anomaly detection (error spike alerts)
* Real-time log simulation
* Clean dashboard with charts and alerts

---

## Architecture

Log Generator → FastAPI API → Processing Layer → SQLite Database → Alerts API → Dashboard

---

## System Design

### 1. Data Source Layer

Simulated log generator that mimics real-world services producing logs.

### 2. API Layer

Handles incoming requests and exposes REST endpoints using FastAPI.

### 3. Processing Layer

Analyzes logs and computes statistics such as log counts and error rates.

### 4. Storage Layer

Uses SQLite to persist logs and allow querying historical data.

### 5. Output Layer

Provides alerts and aggregated data for visualization.

---

## Dashboard Preview

![Dashboard](screenshots/dashboard.png)

---

## Alerts Example

![Alerts](screenshots/alerts.png)

---

## API Documentation (Swagger)

### Logs Endpoint
![Logs API](screenshots/swagger-logs.png)

### Alerts Endpoint
![Alerts API](screenshots/swagger-alerts.png)

---

## How to Run

### 1. Install dependencies

pip install -r requirements.txt

### 2. Run the API

uvicorn app.main:app --reload

### 3. Open API docs

http://127.0.0.1:8000/docs

### 4. Run log simulator

python simulator/log_generator.py

### 5. Open dashboard

Open dashboard/index.html in your browser

---

## Tech Stack

* Python
* FastAPI
* SQLite
* Pydantic
* Chart.js

---

## Example Use Case

The system monitors incoming logs and detects when the number of ERROR logs exceeds a threshold, triggering an alert.

---

## Future Improvements

* Real-time updates (WebSockets)
* Advanced anomaly detection
* Authentication & user roles
* Deployment to cloud

---

## Notes

This project demonstrates backend system design, data processing, and basic monitoring capabilities similar to real-world enterprise systems.
