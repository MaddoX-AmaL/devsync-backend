
# DevSync Backend

A task and project management REST API built using FastAPI, PostgreSQL, SQLAlchemy, and JWT authentication.

## Features

- User registration and login
- Password hashing
- JWT authentication
- User-specific task management
- Task CRUD operations
- Task search and filtering
- Task status tracking
- Task statistics
- Project CRUD operations
- Assign tasks to projects
- Project-specific task retrieval
- Pagination

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT Authentication
- Uvicorn

## Project Structure

```text
devsync-backend/
├── app/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── utils/
│   ├── dependencies.py
│   └── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/MaddoX-AmaL/devsync-backend.git
cd devsync-backend
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

```env
DATABASE_URL=postgresql://postgres:amal@localhost:5432/devsync
SECRET_KEY=6ad75c8bf7eb1bc1ab830542896bf215cbcaad7b81e0cadff69677869aea2127
```

Replace the example values with your actual local database credentials and a securely generated JWT secret.

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the server, visit:

http://127.0.0.1:8000/docs

Interactive API documentation is available through Swagger UI.

## GitHub Repository

https://github.com/MaddoX-AmaL/devsync-backend

## Author

Amal Ghosh A
