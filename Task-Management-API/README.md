# 🚀 Task Management REST API

A clean, production-style REST API for managing tasks, built with **FastAPI** and **SQLAlchemy**. It exposes a full CRUD interface plus search, filtering, sorting, pagination, and statistics — with no frontend, exactly how a real backend service is designed.

## ✨ Features

- Full CRUD operations for tasks
- Input validation with Pydantic
- Filter by `priority`, `status`, `category`
- Sort by any field (`asc` / `desc`)
- Pagination with `skip` / `limit`
- Keyword search across title & description
- Completion statistics endpoint
- Auto-generated interactive docs (`/docs`)

## 🛠 Technologies

- Python
- FastAPI
- SQLAlchemy (ORM)
- Pydantic (validation)
- SQLite (storage)
- Uvicorn (ASGI server)

## 📦 Installation

```bash
pip install -r requirements.txt
```

## ▶️ Running the Server

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.
Interactive documentation at `http://127.0.0.1:8000/docs`.

## 🔌 API Endpoints

| Method | Endpoint                  | Description              |
|--------|---------------------------|--------------------------|
| GET    | `/tasks`                  | List tasks (filter/sort) |
| GET    | `/tasks/search?q=...`     | Search tasks             |
| GET    | `/tasks/stats`            | Get statistics           |
| GET    | `/tasks/{id}`             | Get a single task        |
| POST   | `/tasks`                  | Create a task            |
| PUT    | `/tasks/{id}`             | Update a task            |
| PATCH  | `/tasks/{id}/complete`    | Mark task as completed   |
| DELETE | `/tasks/{id}`             | Delete a task            |

## 📝 Example Requests

**Create a task**
```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Finish API","priority":"High","category":"Work"}'
```

**List high-priority tasks, newest first**
```bash
curl "http://127.0.0.1:8000/tasks?priority=High&sort_by=created_at&order=desc"
```

**Search**
```bash
curl "http://127.0.0.1:8000/tasks/search?q=api"
```

**Mark as complete**
```bash
curl -X PATCH http://127.0.0.1:8000/tasks/1/complete
```

## 🗂 Project Structure

```
Task-Management-API/
├── main.py          # App entry point
├── config.py        # Settings
├── database.py      # DB connection & session
├── models.py        # SQLAlchemy models & enums
├── schemas.py       # Pydantic schemas
├── crud.py          # Database operations
├── routers.py       # API endpoints
├── utils.py         # Helpers
└── data/            # SQLite database
```

## 🔮 Future Improvements

- JWT authentication
- User ownership per task
- PostgreSQL support via environment config
- Unit & integration tests