# FastAPI Auth Template

Template **REST API Authentication** menggunakan **FastAPI**, **SQLAlchemy**, **Alembic**, dan **JWT**.
Project ini dibuat sebagai **starter template** untuk sistem authentication backend yang modular dan scalable.

Template ini dapat digunakan untuk:

* Backend Authentication Service
* Microservice Authentication
* SaaS Backend
* Admin Panel Backend
* Mobile App Backend

---

# Features

* User Registration
* User Login
* JWT Authentication
* Role Based Access
* Activity Logging
* Database Health Check
* Database Migration (Alembic)
* Environment Configuration

Future Feature

* Reset Password
* Refresh Token
* Email Verification

---

# Tech Stack

* **FastAPI**
* **SQLAlchemy**
* **Alembic**
* **MySQL**
* **JWT Authentication**
* **Passlib (Password Hashing)**

---

# Project Structure

```
app
 ├── config
 │   └── database.py
 │
 ├── models
 │   ├── base.py
 │   ├── user.py
 │   ├── role.py
 │   └── user_activity_log.py
 │
 ├── routes
 │   ├── auth.py
 │   └── base.py
 │
 ├── schemas
 │   └── auth.py
 │
 ├── services
 │   └── auth.py
 │
 ├── utils
 │   └── security.py
 │
 └── main.py
```

---

# Setup Project

## 1 Install Dependencies

```
pip install -r requirements.txt
```

---

# Environment Variables

Buat file `.env` di root project

```
ENV=development

DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=password
DB_NAME=fastapi_auth

SECRET_KEY=your_secret_key
```

---

# Generate Secret Key

Untuk membuat **SECRET_KEY yang aman**, gunakan python command langsung dari terminal.

```
python -c "import secrets; print(secrets.token_hex(32))"
```

Contoh output

```
b8f7e9a3d5b6a7c9e4f1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3
```

Masukkan hasil tersebut ke `.env`

```
SECRET_KEY=b8f7e9a3d5b6a7c9e4f1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3
```

---

# Run Application

Karena menggunakan **FastAPI CLI**, jalankan server dengan:

```
fastapi dev app/main.py
```

Server akan berjalan di:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

# Base Endpoint

## Ping API

```
GET /
```

Response

```
{
 "status": "success",
 "message": "API is running",
 "service": "FastAPI Backend",
 "timestamp": "2026-03-05T10:00:00"
}
```

---

## Service Health Check

Digunakan untuk memastikan service berjalan normal.

```
GET /health
```

Response

```
{
 "status": "success",
 "service": "FastAPI Backend",
 "environment": "development",
 "timestamp": "2026-03-05T10:00:00"
}
```

---

## Database Health Check

Digunakan untuk mengecek **koneksi database MySQL**.

```
GET /health/db
```

Jika koneksi berhasil

```
{
 "status": "success",
 "service": "FastAPI Backend",
 "database": "connected",
 "response_time_ms": 12.5,
 "timestamp": "2026-03-05T10:00:00"
}
```

Jika koneksi gagal

```
{
 "status": "error",
 "service": "FastAPI Backend",
 "database": "disconnected",
 "error": "database connection error",
 "timestamp": "2026-03-05T10:00:00"
}
```

---

# Authentication API

## Register

```
POST /register
```

Body Request

```
{
 "fullname": "John Doe",
 "username": "john",
 "email": "john@email.com",
 "password": "123456"
}
```

---

## Login

```
POST /login
```

Response

```
{
 "status": "success",
 "token": "JWT_TOKEN"
}
```

---

## Get Current User

```
GET /user
```

Header

```
Authorization: Bearer TOKEN
```

Response

```
{
 "status": "success",
 "message": "User retrieved successfully",
 "data": {
  "id_user": 1,
  "username": "john",
  "fullname": "John Doe",
  "email": "john@email.com"
 }
}
```

---

# Activity Log

Setiap aktivitas user akan dicatat ke tabel:

```
user_activity_logs
```

Contoh aktivitas yang disimpan:

* Register User
* Login User
* Failed Login
* API Access
* Error Activity

Contoh struktur log

| user_id | action                  | status_code |
| ------- | ----------------------- | ----------- |
| 1       | User login              | 200         |
| 1       | Get user profile        | 200         |
| NULL    | Username already exists | 400         |

---

# Role Management

Sistem authentication ini memiliki **4 level role user** untuk mengatur hak akses API.

| Role           | Deskripsi                        |
| -------------- | -------------------------------- |
| **superadmin** | Akses penuh ke seluruh sistem    |
| **admin**      | Mengelola user dan data tertentu |
| **staff**      | Mengakses fitur operasional      |
| **user**       | Akses dasar aplikasi             |

---

## Role Assignment Logic

Untuk mempermudah setup awal sistem:

1. **User pertama yang melakukan register otomatis menjadi `superadmin`.**
2. **User berikutnya otomatis menjadi `user`.**
3. Role **admin** dan **staff** hanya dapat diberikan oleh **superadmin**.

Contoh hak akses:

* **superadmin** → Full system access
* **admin** → Manage users
* **staff** → Operational features
* **user** → Basic access

---

# Database Migration (Alembic)

## Initialize Alembic

```
alembic init alembic
```

---

## Create Migration

```
alembic revision --autogenerate -m "init"
```

---

## Run Migration

```
alembic upgrade head
```

---

## Rollback Migration

```
alembic downgrade -1
```

---

# Check Migration History

Untuk melihat daftar migration

```
alembic history
```

---

# Python Command (-c)

`python -c` digunakan untuk menjalankan **kode Python langsung dari terminal tanpa membuat file script**.

Contoh penggunaan:

### Generate Secret Key

```
python -c "import secrets; print(secrets.token_hex(32))"
```

### Test Python Module

```
python -c "from app.models.user import User; print(User)"
```

### Test Database Engine

```
python -c "from app.config.database import engine; print(engine)"
```

---

# Development Notes

Template ini dibuat untuk mempermudah development backend authentication dengan arsitektur yang modular dan scalable.

Direkomendasikan untuk digunakan pada:

* SaaS Backend
* Admin Panel API
* Mobile Backend
* Microservice Authentication

---

# Author

FastAPI Authentication Template
