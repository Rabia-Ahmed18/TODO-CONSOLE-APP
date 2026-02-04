# Quickstart Guide: Phase II Full-Stack Todo Application

## Overview
This guide provides instructions for setting up and running the Phase II full-stack todo application locally.

## Prerequisites
- Python 3.10 or higher
- Node.js 18 or higher
- npm or yarn package manager
- PostgreSQL (or access to Neon Serverless PostgreSQL)

## Backend Setup

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd backend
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

### 4. Set Up Environment Variables
```bash
cp .env.example .env
```
Edit the `.env` file and add your Neon PostgreSQL connection string and other required variables:
```
NEON_DATABASE_URL=your_neon_db_connection_string
SECRET_KEY=your_secret_key_for_jwt_tokens
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Run Database Migrations
```bash
alembic upgrade head
```

### 6. Start the Backend Server
```bash
uvicorn src.app.main:app --reload
```
The backend API will be available at `http://localhost:8000`.

## Frontend Setup

### 1. Navigate to Frontend Directory
```bash
cd frontend
```

### 2. Install Dependencies
```bash
npm install
```
or
```bash
yarn install
```

### 3. Set Up Environment Variables
```bash
cp .env.example .env.local
```
Edit the `.env.local` file and add your backend API URL:
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### 4. Start the Development Server
```bash
npm run dev
```
or
```bash
yarn dev
```
The frontend will be available at `http://localhost:3000`.

## Running Both Together

For the complete application experience, run both the backend and frontend servers simultaneously. The frontend will communicate with the backend API for all data operations.

## API Documentation
Once the backend is running, you can access the interactive API documentation at:
- `http://localhost:8000/docs` (Swagger UI)
- `http://localhost:8000/redoc` (ReDoc)

## Testing the Application

### 1. Register a New User
- Visit `http://localhost:3000/sign-up`
- Enter your email and password to create an account

### 2. Log In
- Visit `http://localhost:3000/sign-in`
- Enter your credentials to log in

### 3. Create and Manage Todos
- After logging in, you'll be directed to the dashboard
- Use the interface to create, update, complete, and delete todos

## Troubleshooting

### Common Issues

1. **Database Connection Error**: Verify your Neon PostgreSQL connection string in the `.env` file
2. **Backend Not Connecting to Frontend**: Ensure the `NEXT_PUBLIC_API_URL` in frontend `.env.local` points to your running backend
3. **Migration Errors**: Run `alembic revision --autogenerate -m "Initial migration"` followed by `alembic upgrade head`

### Resetting the Database
If you need to reset the database:
```bash
alembic downgrade base
alembic upgrade head
```