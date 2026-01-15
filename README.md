# User Management System (Full Stack)

A full-stack **User Management System** built using **FastAPI (async)** for the backend and **React + Vite** for the frontend. The system supports **adding, updating, viewing, and soft deleting users**, includes **Swagger API testing**, and **pytest-based backend testing**.

> ⚠️ Note: This implementation uses **SQLite (async)** for development and testing. PostgreSQL SQL is provided **only for documentation/assignment reference**.

---

## 🚀 Features

### Backend

* FastAPI (async-ready)
* SQLAlchemy Async ORM
* Pydantic schemas
* CRUD operations
* Soft delete support
* Swagger UI for API testing
* Pytest for automated API tests
* Clean modular architecture

### Frontend

* React JS
* Vite bundler
* Axios for API calls
* CRUD UI for users

---

## 📁 Project Structure

```
backend/
├── app/
│   ├── api/        # API routes
│   ├── crud/       # Database operations
│   ├── models/     # SQLAlchemy models
│   ├── schemas/    # Pydantic schemas
│   ├── database.py # DB connection
│   └── main.py     # FastAPI app
│
├── tests/
│   ├── conftest.py
│   └── test_users.py
│
├── pytest.ini
└── requirements.txt

frontend/
├── src/
├── vite.config.js
└── package.json
```

---

## ⚙️ Backend Setup (SQLite)

### 1️⃣ Create virtual environment

```bash
cd backend
python -m venv venv
venv\Scripts\activate
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run backend server

```bash
uvicorn app.main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 🧪 Backend Testing (Pytest)

### Run tests

```bash
pytest
```

✔ Uses **SQLite in-memory database**
✔ Tests create, read, update, soft delete APIs

---

## 🎨 Frontend Setup (React + Vite)

### 1️⃣ Install dependencies

```bash
cd frontend
npm install
```

### 2️⃣ Run frontend

```bash
npm run dev
```

Frontend runs at:

```
http://localhost:5173
```

---

## 🔗 API Endpoints

| Method | Endpoint    | Description      |
| ------ | ----------- | ---------------- |
| POST   | /users/     | Create user      |
| GET    | /users/     | List users       |
| PUT    | /users/{id} | Update user      |
| DELETE | /users/{id} | Soft delete user |

---

## 🗃 PostgreSQL SQL (Assignment Reference Only)

> ⚠️ Not used in this project. Provided to satisfy assignment requirement.

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    is_deleted BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 📌 What Is Completed

* ✅ Async FastAPI backend
* ✅ SQLite database
* ✅ CRUD + soft delete
* ✅ Swagger API testing
* ✅ Pytest backend tests
* ✅ React + Vite frontend
* ✅ Frontend–Backend integration
* ✅ Clean project structure

---

## 🧭 What To Do Next (Optional Enhancements)

These are **NOT required**, but useful for real-world projects:

1. Add logging (`logging` module)
2. Add environment variables (`.env`)
3. Add Docker support
4. Add authentication (JWT)
5. Pagination for users list
6. Error handling middleware

---

## 👩‍💻 Author

**Nayera Hassan**
Full Stack Developer (FastAPI | React)

---

## ⭐ Final Note

This project fulfills **all requirements** of the assignment. PostgreSQL is documented, SQLite is used for implementation, and the system is fully functional end-to-end.
