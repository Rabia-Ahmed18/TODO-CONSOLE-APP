# Quickstart Guide: API Communication Standardization and Network Error Resolution

## Prerequisites

- Node.js (v16 or higher)
- npm or yarn package manager
- Backend server running on configured port (default: 8000)

## Setup Instructions

### 1. Environment Configuration
1. Copy `.env.example` to `.env.local`:
   ```bash
   cp .env.example .env.local
   ```

2. Update the environment variables in `.env.local`:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
   ```
   
   Note: Use `NEXT_PUBLIC_` prefix to make the variable available to client-side code.

### 2. Backend Setup
1. Ensure your backend server is running on the configured port
2. Verify the following endpoints are accessible:
   - POST `/auth/register`
   - POST `/auth/login`
   - GET `/health`

### 3. CORS Configuration
For Express.js backend, install and configure the cors package:
```javascript
import cors from 'cors';

const corsOptions = {
  origin: process.env.FRONTEND_URL || 'http://localhost:3000', // Adjust to your frontend URL
  credentials: true,
  optionsSuccessStatus: 200
};

app.use(cors(corsOptions));
```

### 4. Installation
1. Install dependencies:
   ```bash
   npm install
   ```

2. Start the development server:
   ```bash
   npm run dev
   ```

## Troubleshooting Common Issues

### Issue: "Failed to fetch" error during registration
**Cause**: Usually related to environment configuration or CORS policy
**Solution**:
1. Verify `NEXT_PUBLIC_API_URL` is correctly set with proper protocol (http:// or https://)
2. Check that the backend server is running and accessible
3. Confirm CORS policy allows requests from your frontend origin

### Issue: Environment variables not available in browser
**Cause**: Missing `NEXT_PUBLIC_` prefix
**Solution**: Ensure all client-accessible environment variables start with `NEXT_PUBLIC_`

### Issue: CORS errors
**Cause**: Backend not configured to allow frontend origin
**Solution**: Configure CORS middleware to allow your frontend's origin

## Testing Connectivity

### 1. Health Check
Verify the backend is accessible:
```bash
curl http://localhost:8000/api/v1/health
```

### 2. Registration Test
Test the registration endpoint directly:
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com", "password":"password123", "name":"Test User"}'
```

## Error Handling Best Practices

### Frontend Error Handling
The AuthProvider includes robust error handling for network errors:

```typescript
try {
  const response = await fetch(`${API_BASE_URL}/auth/register`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(userData),
  });
  
  if (!response.ok) {
    // Handle HTTP errors (4xx, 5xx)
    const errorData = await response.json();
    throw new Error(errorData.detail || 'Registration failed');
  }
  
  const data = await response.json();
  // Process successful response
} catch (error) {
  if (error instanceof TypeError) {
    // Handle network errors specifically
    console.error('Network error:', error.message);
    console.log('Attempted URL:', `${API_BASE_URL}/auth/register`);
    // Show user-friendly message about network issues
  } else {
    // Handle other errors
    console.error('Error:', error.message);
  }
  throw error;
}
```

### Retry Mechanism
The implementation includes exponential backoff retry logic with a maximum of 3 retries, starting with a 1-second delay.

## Security Considerations

1. **JWT Storage**: Access tokens are stored securely and have short expiration times
2. **Refresh Token Rotation**: Refresh tokens are rotated to prevent token theft
3. **CORS Policy**: Configured to allow only specific origins with credentials enabled
4. **Environment Variables**: Sensitive information is not exposed to client-side code

## Next Steps

1. Implement the AuthProvider with the error handling patterns described
2. Test all authentication flows (register, login, logout)
3. Verify CORS configuration works across different environments
4. Monitor network requests for any remaining connectivity issues