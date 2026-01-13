# Todo Backend API

A FastAPI backend application for managing todos with JWT authentication and Neon PostgreSQL database integration.

## Features

- User authentication with JWT tokens
- Todo management (create, read, update, delete)
- Secure API endpoints with authentication middleware
- Neon Serverless PostgreSQL database with SQLModel ORM
- Alembic for database migrations
- Comprehensive API documentation with Swagger UI

## Tech Stack

- Python 3.12+
- FastAPI
- SQLModel
- Neon PostgreSQL
- Alembic
- python-jose (JWT handling)
- Better Auth integration

## Getting Started

### Prerequisites

- Python 3.12+
- pip
- Neon PostgreSQL database

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file in the root of the backend directory:
```bash
DATABASE_URL=postgresql://username:password@host:port/database_name
SECRET_KEY=your-secret-key-for-jwt
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

3. Run database migrations:
```bash
alembic upgrade head
```

4. Start the development server:
```bash
uvicorn app.main:app --reload
```

5. API documentation will be available at [http://localhost:8000/docs](http://localhost:8000/docs)

## Environment Variables

- `DATABASE_URL`: Connection string for the PostgreSQL database
- `SECRET_KEY`: Secret key for JWT token signing
- `ALGORITHM`: Algorithm used for JWT encoding (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time in minutes

## API Endpoints

### Authentication
- `POST /auth/token` - User login and token generation
- `GET /auth/me` - Get current user info (requires authentication)

### Todos
- `GET /todos/` - Get all todos for current user (requires authentication)
- `POST /todos/` - Create a new todo (requires authentication)
- `GET /todos/{id}` - Get a specific todo (requires authentication)
- `PUT /todos/{id}` - Update a specific todo (requires authentication)
- `DELETE /todos/{id}` - Delete a specific todo (requires authentication)

## Project Structure

```
backend/
├── alembic/
│   ├── versions/         # Migration files
│   └── env.py           # Alembic environment
├── app/
│   ├── api/             # API routes
│   ├── database/        # Database models and connection
│   ├── models/          # SQLModel models
│   ├── schemas/         # Pydantic schemas
│   ├── services/        # Business logic
│   ├── middleware/      # Authentication middleware
│   ├── config.py        # Configuration settings
│   └── main.py          # Application entry point
├── requirements.txt     # Python dependencies
└── readme.md           # This file
```

## Database Models

- `User`: Represents application users with authentication data
- `Todo`: Represents todo items linked to users
- All models use SQLModel for database interactions

## Security

- JWT-based authentication
- Password hashing with bcrypt
- Middleware to protect API endpoints
- Token refresh mechanism