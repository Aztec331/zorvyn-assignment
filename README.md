# 📊 Finance Data Processing & Access Control Backend

## 🚀 Overview

This project is a backend system for managing financial records with role-based access control (RBAC).
It is designed to demonstrate backend engineering principles such as API design, clean architecture, data modeling, and access control.

The system allows different users to interact with financial data based on their roles, ensuring secure and structured access.

---

## 🧠 Key Features

### 👤 User & Role Management

* Create users with roles: **Viewer, Analyst, Admin**
* Update user details and status
* Enforce role-based access control

### 💰 Financial Records Management

* Create, read, update, delete financial records
* Fields:

  * amount
  * type (income/expense)
  * category
  * date
  * notes

### 🔍 Filtering Support

* Filter records by:

  * type
  * category
  * date range

### 📊 Dashboard APIs

* Total income
* Total expenses
* Net balance
* Category-wise totals
* Recent activity

### 🔐 Role-Based Access Control (RBAC)

| Role    | Permissions                     |
| ------- | ------------------------------- |
| Viewer  | Dashboard only                  |
| Analyst | Dashboard + records + filtering |
| Admin   | Full access                     |

### ✅ Validation & Error Handling

* Input validation using Pydantic
* Proper HTTP status codes
* Clean error handling

### 🗄️ Data Persistence

* PostgreSQL database
* SQLAlchemy ORM
* Data integrity using constraints

---

## 🏗️ Project Structure

app/
│
├── main.py
├── database.py
│
├── models/
│   ├── user_model.py
│   ├── record_model.py
│
├── schemas/
│   ├── user_schema.py
│   ├── record_schema.py
│
├── routes/
│   ├── user_routes.py
│   ├── record_routes.py
│   ├── dashboard_routes.py
│
├── services/
│   ├── user_service.py
│   ├── record_service.py
│   ├── dashboard_service.py
│
├── dependencies/
│   ├── role_checker.py

---

## ⚙️ Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* Swagger (FastAPI Docs)

---

## 🔑 Authentication Approach

This project uses **mock authentication via headers**:

x-user-id: <user_id>

This simulates different users without implementing full authentication.

---

## 🔌 API Endpoints

### 👤 Users (Admin only)

* POST /users/ → Create user
* GET /users/ → Get all users
* GET /users/{id} → Get user
* PUT /users/{id} → Update user
* DELETE /users/{id} → Delete user

---

### 💰 Records

* POST /records/ → Create record (Admin)
* GET /records/ → Get records (Analyst, Admin)
* GET /records/{id} → Get record (Analyst, Admin)
* PUT /records/{id} → Update record (Admin)
* DELETE /records/{id} → Delete record (Admin)

---

### 📊 Dashboard

* GET /dashboard/summary → Dashboard data (All roles)

---

## 🧪 How to Run

### 1. Clone Repository

git clone https://github.com/your-username/your-repo.git
cd your-repo

---

### 2. Install Dependencies

pip install -r requirements.txt

---

### 3. Setup PostgreSQL

CREATE DATABASE finance_backend_db;

Update database.py:

DATABASE_URL = "postgresql://username:password@localhost:5432/finance_backend_db"

---

### 4. Run Server

uvicorn app.main:app --reload

---

### 5. Access API Docs

http://127.0.0.1:8000/docs

---

## 🧪 Testing

Use Postman or Swagger.

Add header:
x-user-id: 1

---

## ⚖️ Technical Decisions & Trade-offs

### Why FastAPI?

* High performance
* Automatic Swagger documentation
* Clean dependency injection

### Why PostgreSQL?

* Strong relational integrity
* Suitable for financial data

### Why SQLAlchemy?

* Clean ORM abstraction
* Maintainable DB interactions

### Why Service Layer?

* Separation of concerns
* Better scalability

### Trade-offs

* Used mock authentication instead of JWT (simpler for assignment)
* Avoided over-engineering (no microservices, caching)

---

## 📌 Assumptions

* Authentication simplified using headers
* Roles are predefined (viewer, analyst, admin)
* No pagination implemented (small dataset assumption)

---

## 🚀 Possible Improvements

* JWT Authentication
* Pagination
* Search functionality
* Unit testing
* Deployment (Render / Railway)
* Rate limiting

---

## 🎯 Conclusion

This project demonstrates:

* Clean backend architecture
* Role-based access control
* API design best practices
* Data validation and error handling

The focus was on building a **clear, maintainable, and logically structured backend system**.

---
