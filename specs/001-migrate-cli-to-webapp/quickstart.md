# Quickstart Guide: Todo Application

## Prerequisites

- Python 3.10+ installed
- Node.js 18+ installed
- Neon DB account and connection string
- Git installed

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env and add your Neon DB connection string
```

### 3. Database Setup
```bash
# Run database migrations
alembic upgrade head
```

### 4. Frontend Setup
```bash
# Navigate to frontend directory
cd ../frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env
# Edit .env and add your backend API URL
```

### 5. Running the Applications

#### Backend (API Server)
```bash
cd backend
# Activate virtual environment if not already done
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Start the backend server
uvicorn main:app --reload --port 8000
```
The API will be available at `http://localhost:8000`

#### Frontend (Web Application)
```bash
cd frontend
npm run dev
```
The web app will be available at `http://localhost:3000`

## API Documentation
The API documentation is available at `http://localhost:8000/docs` when the backend is running.

## Development Commands

### Backend
```bash
# Run tests
pytest

# Run linter
flake8 src/

# Format code
black src/
```

### Frontend
```bash
# Run tests
npm run test

# Run linter
npm run lint

# Build for production
npm run build
```

## Environment Variables

### Backend (.env)
```
NEON_DATABASE_URL=your_neon_db_connection_string
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Frontend (.env)
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Database Migrations
```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```