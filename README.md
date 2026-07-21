# 🚀 FlyRank Task API

A production-ready Task Management REST API built with FastAPI following clean architecture principles.

## ✨ Features

- CRUD Task Management
- SQLite Database
- SQLModel ORM
- Repository Pattern
- Service Layer
- Dependency Injection
- Automatic Database Initialization
- Docker Support
- GitHub Actions CI
- Swagger/OpenAPI Documentation
- Health Check Endpoint
- Search Tasks
- Filter Tasks
- Sort Tasks
- Task Statistics

---

## 🏗 Tech Stack

- Python 3.13
- FastAPI
- SQLModel
- SQLite
- Uvicorn
- Pytest
- Docker
- GitHub Actions

---

## 📂 Project Structure

```text
app/
├── api/
├── core/
├── db/
├── models/
├── repositories/
├── schemas/
├── services/
└── main.py

tests/
Dockerfile
docker-compose.yml
README.md
```

---

## 🚀 Running Locally

```bash
python -m venv .venv

source .venv/bin/activate
# Windows
.venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

---

## 🐳 Docker

```bash
docker compose up --build
```

---

## 📚 API Documentation

Swagger UI

```
http://localhost:8000/docs
```

ReDoc

```
http://localhost:8000/redoc
```

---

## ❤️ Health Check

```
GET /health/
```

---

## 📌 Main Endpoints

```
GET    /api/v1/tasks
GET    /api/v1/tasks/{id}
POST   /api/v1/tasks
PUT    /api/v1/tasks/{id}
DELETE /api/v1/tasks/{id}
```

---

## 🔍 Advanced Endpoints

```
GET /api/v1/tasks?search=FastAPI

GET /api/v1/tasks?done=true

GET /api/v1/tasks?sort=title

GET /api/v1/tasks/stats/summary
```

---

## 🧪 Testing

```bash
pytest
```

---

## 📸 Screenshots

Add:

- Swagger UI
- DB Browser for SQLite
- GitHub Actions
- Docker Running

---

## 👨‍💻 Author

Arif Khan
Backend AI Engineering Intern — FlyRank