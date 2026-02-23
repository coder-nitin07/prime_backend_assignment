# 📌 Project Documentation
Scalable REST API with Authentication & Role-Based Access

# 1️⃣ Project Objective

Build a secure, scalable backend system using FastAPI with:
• JWT-based authentication
• Role-Based Access Control (RBAC)
• CRUD operations on a secondary entity (Tasks)
• Proper validation, error handling, and API versioning
• Basic frontend UI to demonstrate API usage
• Test automation
• Production-ready project structure

Goal: Demonstrate backend engineering capability beyond basic CRUD.

# 2️⃣ Tech Stack
| Layer             | Technology                 |
| ----------------- | -------------------------- |
| Backend Framework | FastAPI                    |
| Database          | PostgreSQL                 |
| ORM               | SQLAlchemy                 |
| Authentication    | passlib + python-jose      |
| Testing           | pytest                     |
| API Docs          | Swagger (FastAPI built-in) |
| Frontend          | Vanilla JS                 |
| Version Control   | GitHub                     |

# 3️⃣ System Architecture Overview

Client (Vanilla JS)
      ↓
FastAPI REST API (v1)
      ↓
Authentication Layer (JWT + Role Validation)
      ↓
Service Layer
      ↓
SQLAlchemy ORM
      ↓
PostgreSQL Database

# 4️⃣ Database Design

🧑 User Entity
| Field         | Type              | Description       |
| ------------- | ----------------- | ----------------- |
| id            | UUID / Integer    | Primary key       |
| email         | String            | Unique            |
| password_hash | String            | Hashed password   |
| role          | Enum (user/admin) | Role-based access |
| is_active     | Boolean           | Soft status check |
| created_at    | Timestamp         | Auto generated    |


📝 Task Entity (Secondary Entity)
| Field       | Type           | Description    |
| ----------- | -------------- | -------------- |
| id          | UUID / Integer | Primary key    |
| title       | String         | Required       |
| description | Text           | Optional       |
| completed   | Boolean        | Default false  |
| owner_id    | FK → User.id   | Task owner     |
| created_at  | Timestamp      | Auto generated |


# 5️⃣ Core Backend Features
🔐 Authentication APIs

POST /api/v1/auth/register
• Register new user
• Hash password using passlib
• Default role = user

POST /api/v1/auth/login
• Verify credentials
• Generate JWT token
• Include:
    • user_id
    • role
    • expiry


👥 Role-Based Access Control
Roles:
• user
• admin


Rules:
| Action                  | User | Admin |
| ----------------------- | ---- | ----- |
| View own tasks          | ✅    | ✅     |
| Create task             | ✅    | ✅     |
| Update own task         | ✅    | ✅     |
| Delete own task         | ✅    | ✅     |
| Access all users' tasks | ❌    | ✅     |
| Promote user            | ❌    | ✅     |


Authorization Flow:
1. Decode JWT
2. Validate token
3. Fetch user from DB
4. Confirm role & active status



📝 Task CRUD APIs

POST /api/v1/tasks
• Create task (authenticated)

GET /api/v1/tasks
• User → only own tasks
• Admin → all tasks
• Supports pagination

GET /api/v1/tasks/{id}
• Access control enforced

PUT /api/v1/tasks/{id}
• Update if owner or admin

DELETE /api/v1/tasks/{id}
• Delete if owner or admin


# 6️⃣ API Versioning Strategy

Base prefix:
/api/v1/

Future expansion:
/api/v2/

Ensures backward compatibility.


# 7️⃣ Validation & Error Handling
• Pydantic schemas for request/response
• Input sanitization
• Proper HTTP status codes:
    • 200 OK
    • 201 Created
    • 400 Bad Request
    • 401 Unauthorized
    • 403 Forbidden
    • 404 Not Found
    • 422 Validation Error

Global exception handlers implemented.


# 8️⃣ Security Practices
• Password hashing (bcrypt via passlib)
• JWT expiration
• Role stored in JWT + verified in DB
• Protected routes via dependency injection
• No plaintext passwords stored
• Input validation via Pydantic

Optional:
• Rate limiting (future)
• Refresh tokens (future)


# 9️⃣ Testing Strategy

Using pytest.

Test Cases:

Auth
• Register success
• Duplicate email
• Login success
• Login invalid credentials

Tasks
• Create task
• Unauthorized access
• Access other user task (403)
• Admin access all tasks

Goal: Demonstrate automation & reliability.



# 🔟 Frontend Scope (Minimal but Functional)

Vanilla JS UI with:

Pages:
• Register
• Login
• Dashboard

Features:
• Store JWT in memory/localStorage
• Attach JWT to Authorization header
• CRUD task operations
• Display API response messages

Focus: API integration, not UI beauty.


# 1️⃣1️⃣ Scalability Note (For README)

Future improvements:
• Separate auth service (microservice architecture)
• Redis caching layer
• Horizontal scaling with load balancer
• Docker containerization
• Background workers for async tasks
• CI/CD pipeline

# 1️⃣2️⃣ Folder Structure
backend/
 ├── app/
 │    ├── main.py
 │    ├── core/
 │    ├── models/
 │    ├── schemas/
 │    ├── routes/
 │    ├── services/
 │    ├── db/
 │    ├── dependencies/
 │
 ├── tests/
 ├── requirements.txt
 ├── .env
 ├── README.md

 Frontend:
 frontend/
 ├── index.html
 ├── login.html
 ├── register.html
 ├── dashboard.html
 ├── js/
 └── css/


 # 1️⃣3️⃣ Evaluation Alignment
 | Criteria             | Covered? |
| -------------------- | -------- |
| REST API design      | ✅        |
| DB schema design     | ✅        |
| JWT security         | ✅        |
| Role-based access    | ✅        |
| Frontend integration | ✅        |
| Test automation      | ✅        |
| Scalability thinking | ✅        |


# Final Stack Locked (Realistic & Strong)
• FastAPI
• PostgreSQL
• SQLAlchemy ORM
• passlib
• python-jose
• pytest
• Vanilla JS

No Alembic (for now).

# 💎 Final Positioning

This project demonstrates:
• Backend architecture thinking
• Security-first mindset
• Proper layering
• Clean DB relationships
• Production awareness
• Test automation discipline