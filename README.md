# global-rate-limiter
# 🚦 Global Rate Limiter as a Service

A distributed, Redis-backed Rate Limiter built with **Flask**, **Redis**, and **Docker**.

This project was developed as part of the **Abuja Tech Challenge Qualification Task**. It provides configurable rate-limiting algorithms capable of running correctly across multiple application instances using Redis as a shared datastore.

---

# Features

- ✅ Fixed Window Algorithm
- ✅ Sliding Window Algorithm
- ✅ Token Bucket Algorithm
- ✅ Leaky Bucket Algorithm
- ✅ Dynamic algorithm selection
- ✅ Client-specific request limits
- ✅ Redis-backed distributed state
- ✅ Docker deployment
- ✅ Fail-safe mode when Redis is unavailable
- ✅ Request logging
- ✅ Unit Tests
- ✅ Load Testing

---

# Technologies

- Python 3.11
- Flask
- Redis
- Docker
- Pytest
- Locust

---

# System Architecture

```mermaid
flowchart LR

A[Client]

A --> B[Flask API]

B --> C[Algorithm Selector]

C --> D[Fixed Window]
C --> E[Sliding Window]
C --> F[Token Bucket]
C --> G[Leaky Bucket]

D --> H[(Redis)]
E --> H
F --> H
G --> H

H --> I[JSON Response]

I --> A
```

---

# Request Flow

```mermaid
sequenceDiagram

participant Client
participant Flask
participant Selector
participant Redis

Client->>Flask: HTTP Request

Flask->>Selector: Select Algorithm

Selector->>Redis: Read/Update Client Data

Redis-->>Selector: Allow / Reject

Selector-->>Flask: Response

Flask-->>Client: JSON
```

---

# Decision Process

```mermaid
flowchart TD

Start

Start --> ReceiveRequest

ReceiveRequest --> ChooseAlgorithm

ChooseAlgorithm --> ReadRedis

ReadRedis --> CheckLimit

CheckLimit -->|Allowed| LogRequest

CheckLimit -->|Rejected| Reject

LogRequest --> ReturnAllowed

Reject --> Return429

ReturnAllowed --> End

Return429 --> End
```

---

# Project Structure

```mermaid
graph TD

A[global-rate-limiter]

A --> B[app]

B --> C[algorithms]

C --> D[fixed_window.py]
C --> E[sliding_window.py]
C --> F[token_bucket.py]
C --> G[leaky_bucket.py]

B --> H[routes.py]
B --> I[redis_client.py]
B --> J[algorithm_selector.py]
B --> K[client_limits.py]
B --> L[logger.py]

A --> M[tests]

A --> N[docker-compose.yml]

A --> O[Dockerfile]

A --> P[requirements.txt]

A --> Q[README.md]
```

---

# Algorithm Comparison

| Algorithm | Advantages | Disadvantages |
|------------|------------|---------------|
| Fixed Window | Simple and fast | Burst traffic at window boundaries |
| Sliding Window | Smooth limiting | More Redis operations |
| Token Bucket | Allows bursts | Requires token refill logic |
| Leaky Bucket | Constant output rate | Does not allow bursts |

---

# API

Default (Sliding Window)

```
GET /
```

Fixed Window

```
GET /?algorithm=fixed
```

Sliding Window

```
GET /?algorithm=sliding
```

Token Bucket

```
GET /?algorithm=token
```

Leaky Bucket

```
GET /?algorithm=leaky
```

---

# Running with Docker

Start Redis

```bash
docker compose up --build
```

Run Flask

```bash
python run.py
```

---

# Running Tests

```bash
pytest
```

Example

```
====================
5 passed
====================
```

---

# Load Testing

Run Locust

```bash
locust -f tests/test_load.py
```

Open

```
http://localhost:8089
```

Configure users and spawn rate before starting the test.

---



---

# Logging

Every successful request records:

- Client IP
- Algorithm used
- Timestamp
- Status

Example

```
2026-07-20 00:21:13

Client=127.0.0.1

Algorithm=Sliding Window

Status=ALLOWED
```

---

# Fail-safe Strategy

If Redis becomes temporarily unavailable, the application enters **fail-safe mode** by allowing requests instead of blocking all traffic, ensuring high availability.

---

# Future Improvements

- Authentication
- Prometheus monitoring
- Grafana dashboard
- Client analytics dashboard
- Persistent database
- Kubernetes deployment

---

# Author

**Nnenna Egerue**

Biomedical Engineering Student

Afe Babalola University

GitHub: https://github.com/nn698
