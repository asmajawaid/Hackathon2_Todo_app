# Quickstart Guide: Todo Backend JWT Authentication

## Prerequisites
- Python 3.12+
- pip package manager
- Neon PostgreSQL database instance
- Better Auth configured on frontend

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
Create a `.env` file in the project root:
```env
DATABASE_URL=postgresql+asyncpg://username:password@neon-host:5432/database-name
JWT_SECRET=your-jwt-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Database Setup
```bash
# Run database migrations
alembic upgrade head
```

### 6. Start the Application
```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

## API Endpoints

### Authentication
All endpoints require JWT token in Authorization header as `Bearer {token}`

### Task Management
- `GET /api/tasks` - Get all user's tasks
- `POST /api/tasks` - Create new task
- `GET /api/tasks/{id}` - Get specific task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task
- `PATCH /api/tasks/{id}/complete` - Toggle completion status

## Testing
```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=app
```

## Environment Variables
- `DATABASE_URL`: Connection string for Neon PostgreSQL
- `JWT_SECRET`: Secret key for JWT token verification
- `ALGORITHM`: Algorithm used for JWT (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time (default: 30)