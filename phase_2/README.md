# Phase 2: Full-Stack Todo Application

This directory contains the implementation of a complete full-stack todo application with authentication and database persistence.

## Overview

Phase 2 transforms the console-based todo application from Phase 1 into a modern web application featuring:
- A Next.js frontend with responsive design
- A FastAPI backend with JWT authentication
- Neon Serverless PostgreSQL database
- Better Auth for secure user authentication

## Architecture

The application follows a microservice architecture with clear separation between frontend and backend:

```
phase_2/
├── backend/                 # FastAPI backend server
│   ├── app/                 # Application code
│   │   ├── api/             # API routes
│   │   ├── database/        # Database models and connections
│   │   ├── models/          # SQLModel models
│   │   ├── schemas/         # Pydantic schemas
│   │   └── services/        # Business logic
│   ├── alembic/             # Database migration files
│   └── requirements.txt     # Python dependencies
├── frontend/                # Next.js frontend application
│   ├── app/                 # Next.js App Router pages
│   ├── components/          # Reusable UI components
│   ├── lib/                 # Utility functions
│   └── package.json         # Node.js dependencies
└── README.md               # This file
```

## Features

### Backend (FastAPI)
- JWT-based authentication and authorization
- Todo CRUD operations with user isolation
- SQLModel ORM with Neon PostgreSQL
- Alembic for database migrations
- Comprehensive API documentation with Swagger UI

### Frontend (Next.js)
- Responsive user interface with Tailwind CSS
- User authentication flows (sign up, sign in, sign out)
- Real-time todo management
- Form validation and error handling
- Modern UI/UX design

## Technology Stack

### Backend
- Python 3.12+
- FastAPI for API development
- SQLModel for ORM
- Neon Serverless PostgreSQL for database
- python-jose for JWT handling
- Uvicorn for ASGI server

### Frontend
- Next.js 16+ with App Router
- React 18
- TypeScript
- Tailwind CSS for styling
- Better Auth for authentication
- SWR for data fetching

## Setup Instructions

### Backend Setup
1. Navigate to the backend directory: `cd phase_2/backend`
2. Install Python dependencies: `pip install -r requirements.txt`
3. Set up environment variables for database connection
4. Run database migrations: `alembic upgrade head`
5. Start the server: `uvicorn app.main:app --reload`

### Frontend Setup
1. Navigate to the frontend directory: `cd phase_2/frontend`
2. Install dependencies: `npm install`
3. Create `.env.local` with backend API URL
4. Start development server: `npm run dev`

## API Endpoints

### Authentication
- `POST /auth/token` - User login and token generation
- `GET /auth/me` - Get current user info

### Todo Management
- `GET /todos/` - Retrieve user's todos
- `POST /todos/` - Create a new todo
- `GET /todos/{id}` - Get a specific todo
- `PUT /todos/{id}` - Update a specific todo
- `DELETE /tos/{id}` - Delete a specific todo

## Database Schema

The application uses the following main tables:
- `users` - Stores user account information
- `todos` - Stores todo items linked to users

## Security Features

- JWT token-based authentication
- Password hashing with industry-standard algorithms
- Request validation and sanitization
- User data isolation
- Secure session management

## Development

For development workflows, refer to the individual README files in the backend and frontend directories.

## Deployment

The application is designed to be deployed with:
- Backend: Any cloud provider supporting Python applications (Heroku, AWS, GCP, etc.)
- Frontend: Vercel, Netlify, or any static hosting service
- Database: Neon Serverless PostgreSQL