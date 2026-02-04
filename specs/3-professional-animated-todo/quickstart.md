# Quickstart Guide: Professional Animated Todo App

## Overview
This guide provides instructions for setting up and running the Professional Animated Todo Application with the "Executive Clarity" design system locally.

## Prerequisites
- Node.js 18 or higher
- npm or yarn package manager
- Python 3.12 or higher
- pip package manager

## Frontend Setup (Enhanced UI/UX)

### 1. Navigate to Frontend Directory
```bash
cd frontend
```

### 2. Install Dependencies
```bash
npm install
# Additional dependencies for animations and icons
npm install framer-motion lucide-react
```

### 3. Set Up Tailwind CSS with Custom Palette
Ensure your `tailwind.config.ts` includes the custom color palette:
```ts
module.exports = {
  theme: {
    extend: {
      colors: {
        slate: {
          50: '#F8FAFC',
          100: '#F1F5F9',
          200: '#E2E8F0',
          300: '#CBD5E1',
          400: '#94A3B8',
          500: '#64748B',
          600: '#475569',
          700: '#334155',
          800: '#1E293B',
          900: '#0F172A',
        },
        blue: {
          500: '#3B82F6',
        },
        emerald: {
          500: '#10B981',
        }
      }
    }
  }
}
```

### 4. Set Up Environment Variables
```bash
cp .env.example .env.local
```
Edit the `.env.local` file and add your backend API URL:
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### 5. Start the Development Server
```bash
npm run dev
```
The frontend will be available at `http://localhost:3000`.

## Backend Setup

### 1. Navigate to Backend Directory
```bash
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
Edit the `.env` file and add your database connection string and other required variables:
```
DATABASE_URL=sqlite:///./todo_app.db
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

## Running Both Together

For the complete application experience with the enhanced UI/UX, run both the backend and frontend servers simultaneously. The frontend will communicate with the backend API for all data operations.

## API Documentation
Once the backend is running, you can access the interactive API documentation at:
- `http://localhost:8000/docs` (Swagger UI)
- `http://localhost:8000/redoc` (ReDoc)

## Testing the Enhanced UI/UX

### 1. Register a New User
- Visit `http://localhost:3000/sign-up`
- Enter your email and password to create an account

### 2. Log In
- Visit `http://localhost:3000/sign-in`
- Enter your credentials to log in

### 3. Experience the Professional UI
- After logging in, you'll see the "Executive Clarity" design with:
  - Dark theme with slate color palette
  - Smooth animations when adding/completing tasks
  - Micro-interactions on hover and click
  - Glassmorphism navigation elements
  - Accessible focus states

### 4. Customize Preferences
- Access the preferences panel to customize:
  - Theme (dark/light/system)
  - Animation settings (enabled/reduced)
  - Font size
  - High contrast mode

## Troubleshooting

### Common Issues

1. **Animations not working**: Verify that `framer-motion` is properly installed and imported
2. **Colors not displaying correctly**: Check that Tailwind CSS is properly configured with the custom color palette
3. **Glassmorphism effect not appearing**: Ensure browser supports backdrop-filter (modern browsers required)
4. **Accessibility features not working**: Verify proper semantic HTML and ARIA attributes

### Performance Optimization
If animations are causing performance issues:
- Reduce animation complexity
- Use CSS transforms and opacity for better performance
- Consider implementing a "reduce motion" setting for users with motion sensitivity