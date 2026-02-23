# Task Management System (FastAPI + Vanilla JS)

A simple yet complete Task Management System built with FastAPI for the backend and Vanilla JavaScript for the frontend.

This project demonstrates:
• JWT-based authentication
• Role-Based Access Control (RBAC)
• Ownership-based authorization
• Input validation and error handling
• API testing with pytest
• Frontend integration with backend APIs

####  Features

- Authentication
• User Registration
• User Login (JWT-based authentication)
• Secure password hashing

- Authorization
• Role-Based Access Control (Admin / User)
• Users can only access their own tasks
• Admin can access all tasks

- Task Management
• Create, read, update, and delete tasks
• Pagination support for task lists

- API Quality
• Consistent error responses
• Custom exception handling
• Proper HTTP status codes
• Input validation using Pydantic

- Testing
• Automated tests using pytest
• Tests for authentication, authorization, and task ownership

- Frontend
• Simple registration, login, and dashboard pages
• Tasks CRUD via API
• JWT stored in localStorage

## Tech Stack

Backend: FastAPI, SQLAlchemy, PostgreSQL, JWT, Pytest
Frontend: HTML, CSS, Vanilla JS


## Project Structure

backend/
    app/
    tests/
frontend/
    register.html
    login.html
    dashboard.html


## Setup Instructions

## 1. Clone the repo
git clone <your-repo-url>
cd backend


## 2. Create a virtual environment
python -m venv venv


## 3. Activate it
Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate


## 4. Install dependencies
pip install -r requirements.txt

## 5. Set up environment variables

Create a .env file in backend/ with:
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

## 6. Run the backend
uvicorn app.main:app --reload

Server will be available at http://127.0.0.1:8000.


### Running Tests

From the backend/ folder:
python -m pytest -v

Tests cover:

User registration & login

Unauthorized access

Ownership validation

CRUD operations

Tests cover:
• User registration & Login
• Unauthorized access
• Ownership rules
• CRUD validation

## API Endpoints

- Auth
• POST `/api/v1/auth/register`
• POST `/api/v1/auth/login`

- Tasks
• GET `/api/v1/tasks/`
• POST `/api/v1/tasks/`
• GET `/api/v1/tasks/{id}`
• PUT `/api/v1/tasks/{id}`
• DELETE `/api/v1/tasks/{id}`



## Highlights
• Clean modular structure
• Dependency injection for DB sessions
• Stateless JWT auth
• Role-based and ownership authorization
• Centralized exception handling
• Pagination for scalability
• Automated API testing