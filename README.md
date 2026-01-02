# Full-Stack Todo Application

This is a full-stack todo application built with FastAPI/SQLModel for the backend and Next.js/Tailwind CSS for the frontend.

## Features

- **Full CRUD Operations**: Create, read, update, and delete todo items
- **Priorities**: Assign priority levels (Low, Medium, High) to todo items
- **Tags**: Assign multiple tags to todo items with many-to-many relationships
- **Search, Filter, Sort**: Find and organize tasks based on various criteria
- **Pagination**: Handle large numbers of todo items efficiently
- **Responsive UI**: Works well on different screen sizes

## Architecture

### Backend
- **Framework**: FastAPI
- **Database**: SQLModel with PostgreSQL (Neon DB)
- **Migrations**: Alembic
- **API**: RESTful endpoints with full typing

### Frontend
- **Framework**: Next.js (App Router)
- **Styling**: Tailwind CSS
- **State Management**: TanStack Query (React Query)
- **API Integration**: Custom API service

## Project Structure

```
backend/
├── src/
│   ├── app/
│   │   ├── api/
│   │   │   ├── v1/
│   │   │   │   ├── endpoints/
│   │   │   │   │   ├── todos.py
│   │   │   │   │   └── tags.py
│   │   │   │   └── router.py
│   │   ├── models/
│   │   │   ├── todo.py
│   │   │   ├── tag.py
│   │   │   └── priority.py
│   │   ├── schemas/
│   │   │   ├── todo.py
│   │   │   ├── tag.py
│   │   │   └── priority.py
│   │   ├── database/
│   │   │   └── database.py
│   │   └── core/
│   │       └── config.py
│   ├── alembic/
│   └── main.py
├── requirements.txt
└── alembic.ini

frontend/
├── src/
│   ├── app/
│   │   ├── components/
│   │   │   ├── TodoItem.tsx
│   │   │   ├── TodoList.tsx
│   │   │   ├── TodoForm.tsx
│   │   │   ├── TodoFilter.tsx
│   │   │   └── TodoSort.tsx
│   │   ├── lib/
│   │   │   └── api.ts
│   │   └── types/
│   │       └── todo.ts
│   ├── styles/
│   └── hooks/
│       └── useTodos.ts
├── package.json
└── page.tsx
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ````
   cd backend
   ````

2. Create and activate a virtual environment:
   ````
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ````

3. Install dependencies:
   ````
   pip install -r requirements.txt
   ````

4. Set up environment variables:
   ````
   cp .env.example .env
   # Edit .env and add your Neon DB connection string
   ````

5. Run database migrations:
   ````
   alembic upgrade head
   ````

6. Start the backend server:
   ````
   uvicorn src.app.main:app --reload
   ````

### Frontend Setup

1. Navigate to the frontend directory:
   ````
   cd frontend
   ````

2. Install dependencies:
   ````
   npm install
   ````

3. Set up environment variables:
   ````
   cp .env.example .env
   # Edit .env and add your backend API URL
   ````

4. Start the development server:
   ````
   npm run dev
   ````

## API Documentation

The API documentation is available at `http://localhost:8000/docs` when the backend is running.

## Environment Variables

### Backend (.env)
````
NEON_DATABASE_URL=your_neon_db_connection_string
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
````

### Frontend (.env)
````
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
````

## Database Migrations

To create a new migration:
````
alembic revision --autogenerate -m "Description of changes"
````
To apply migrations:
````
alembic upgrade head
````
To rollback migration:
````
alembic downgrade -1
````