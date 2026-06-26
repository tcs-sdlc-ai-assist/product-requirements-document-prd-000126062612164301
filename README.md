# TaskFlow API

A backend-only REST API for task management built with **Python 3.12** and **FastAPI**. It provides full CRUD operations for tasks with filtering, sorting, and search capabilities.

## Tech Stack

| Layer        | Technology                  |
| ------------ | --------------------------- |
| Language     | Python 3.12                 |
| Framework    | FastAPI                     |
| ORM          | SQLModel                    |
| Database     | SQLite                      |
| Validation   | Pydantic v2                 |
| Server       | Uvicorn                     |
| Container    | Docker                      |

## Project Structure

```
app/
├── core/
│   ├── config.py          # Settings loaded from environment
│   └── database.py        # SQLite engine & session management
├── models/
│   └── task.py            # SQLModel Task entity
├── repositories/
│   └── task_repository.py # Data-access layer
├── routers/
│   ├── health.py          # Liveness endpoints (/ and /health)
│   └── tasks.py           # Task CRUD endpoints
├── schemas/
│   └── task.py            # Pydantic request/response schemas
├── services/
│   └── task_service.py    # Business logic layer
└── main.py                # Application entry point
```

## Setup Instructions

### Prerequisites

- Python 3.12+

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd taskflow-api

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt

# Copy the environment template and adjust if needed
cp .env.example .env
```

## Running the Application

### Development (with auto-reload)

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
```

### Production

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

The server starts on **http://localhost:8080**.

## API Endpoints

| Method   | Path               | Description                                      |
| -------- | ------------------ | ------------------------------------------------ |
| `GET`    | `/`                | Health check — returns `{"status": "ok"}`         |
| `GET`    | `/health`          | Health check — returns `{"status": "ok"}`         |
| `POST`   | `/api/tasks`       | Create a new task                                |
| `GET`    | `/api/tasks`       | List tasks (supports query params below)         |
| `GET`    | `/api/tasks/{id}`  | Get a single task by ID                          |
| `PATCH`  | `/api/tasks/{id}`  | Partially update an existing task                |
| `DELETE` | `/api/tasks/{id}`  | Delete a task (returns 204 No Content)            |
| `GET`    | `/docs`            | Interactive Swagger UI documentation             |

### Query Parameters for `GET /api/tasks`

| Parameter | Type     | Description                                |
| --------- | -------- | ------------------------------------------ |
| `status`  | `string` | Filter by completion status                |
| `sort`    | `string` | Sort field                                 |
| `q`       | `string` | Full-text search query across task fields  |

### Example Requests

**Create a task:**

```bash
curl -X POST http://localhost:8080/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "notes": "Milk, eggs, bread", "priority": 1}'
```

**List tasks with filtering:**

```bash
curl "http://localhost:8080/api/tasks?status=completed&sort=priority"
```

**Search tasks:**

```bash
curl "http://localhost:8080/api/tasks?q=groceries"
```

**Update a task:**

```bash
curl -X PATCH http://localhost:8080/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

**Delete a task:**

```bash
curl -X DELETE http://localhost:8080/api/tasks/1
```

## Environment Variables

| Variable       | Default                    | Description                          |
| -------------- | -------------------------- | ------------------------------------ |
| `DATABASE_URL` | `sqlite:///./taskflow.db`  | Database connection URL              |
| `PORT`         | `8080`                     | Port the server listens on           |

Copy `.env.example` to `.env` and adjust values as needed. Never commit the real `.env` file — it is excluded via `.gitignore`.

## Docker

### Build the image

```bash
docker build -t taskflow-api .
```

### Run the container

```bash
docker run -p 8080:8080 taskflow-api
```

The API will be available at **http://localhost:8080**.

## License

This project is **private and proprietary**. All rights reserved.
