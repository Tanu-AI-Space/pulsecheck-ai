# PulseCheck AI

AI-powered API monitoring and incident intelligence platform.

## Overview

PulseCheck AI is a developer-focused platform designed to
monitor API availability, analyze performance, detect anomalies
and assist with incident investigation.

## Current Features

- FastAPI backend
- Application health endpoint
- Modular API architecture
- Automated API tests
- Interactive Swagger documentation

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Pytest
- HTTPX

## Project Structure

See the backend directory for application code and tests.

## Local Setup

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd pulsecheck-ai
```
Create virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
```


Install dependencies:
```bash
pip install -r backend/requirements.txt
```


Run application:
```bash
cd backend
uvicorn app.main:app --reload
```


API Documentation
```bash
http://127.0.0.1:8000/docs
```
Running Tests
From the backend directory:
```bash
python -m pytest
```


Roadmap
- API registration
- Async API monitoring
- PostgreSQL integration
- Redis background processing
- ML-based anomaly detection
- RAG-powered incident intelligence
- Agentic AI investigation
- Dashboard and deployment
