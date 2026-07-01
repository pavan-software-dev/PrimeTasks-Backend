# PrimeTasks Backend API

## Project Overview
This is a backend REST API built using FastAPI and PostgreSQL.  
It includes authentication, role-based access, and task management.

---

## Tech Stack
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT Authentication
- Python

---

## Features

### Authentication
- User Registration
- User Login
- JWT Token-based authentication

### Authorization
- Role-based access (user / admin)

### Task Management
- Create task
- View own tasks
- Delete own tasks

---

## How to Run

### 1. Install dependencies
pip install -r requirements.txt

### 2. Start server
uvicorn app.main:app --reload

### 3. Open API docs
http://127.0.0.1:8000/docs

---

## Authentication Flow
1. Register a user
2. Login to get JWT token
3. Click Authorize in Swagger
4. Paste token as:
Bearer <your_token>

---

## API Endpoints

### Auth
- POST /api/v1/auth/register
- POST /api/v1/auth/login

### Tasks
- POST /api/v1/tasks
- GET /api/v1/tasks
- DELETE /api/v1/tasks/{id}

---

## Roles
- user → can manage own tasks
- admin → future extension

---

## Note
This project demonstrates backend fundamentals including authentication, authorization, and database integration.