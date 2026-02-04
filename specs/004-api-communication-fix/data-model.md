# Data Model: API Communication Standardization and Network Error Resolution

## AuthProvider State Model

### User Entity
- **id**: number (unique identifier)
- **email**: string (valid email format)
- **name**: string (user display name)
- **created_at**: string (ISO date format)
- **updated_at**: string (ISO date format)

### Token Entity
- **access_token**: string (JWT token)
- **refresh_token**: string (JWT refresh token)
- **expires_in**: number (seconds until expiration)
- **token_type**: string (typically "bearer")

### AuthProvider State
- **user**: User | null (currently authenticated user)
- **token**: string | null (current access token)
- **isLoading**: boolean (authentication state loading indicator)
- **isAuthenticated**: boolean (authentication status)
- **error**: string | null (last error message)

## API Response Models

### AuthResponse
- **success**: boolean (request success status)
- **data**: object
  - **user**: User (authenticated user data)
  - **access_token**: string (JWT access token)
  - **refresh_token**: string (JWT refresh token)
  - **expires_in**: number (token expiration in seconds)
- **message**: string (optional success message)

### ErrorResponse
- **success**: boolean (always false for errors)
- **error**: string (error message)
- **status_code**: number (HTTP status code)
- **timestamp**: string (ISO date format)

### HealthCheckResponse
- **status**: string ("ok" for healthy)
- **timestamp**: string (ISO date format)
- **version**: string (API version)
- **uptime**: number (seconds since startup)

## Validation Rules

### User Validation
- Email must be a valid email format
- Email must be unique
- Name must be 1-100 characters
- User ID must be positive integer

### Token Validation
- Access tokens must be valid JWT format
- Tokens must not be expired
- Refresh tokens must be associated with valid user

### Request Validation
- Registration requests must include valid email and password
- Passwords must meet complexity requirements
- Requests must include proper authentication headers when required

## State Transitions

### Authentication States
1. **Uninitialized** → **Initializing**: App starts
2. **Initializing** → **Authenticated**: Valid token found in storage
3. **Initializing** → **Unauthenticated**: No valid token found
4. **Unauthenticated** → **Authenticating**: Login/register initiated
5. **Authenticating** → **Authenticated**: Successful login/register
6. **Authenticating** → **Unauthenticated**: Failed login/register
7. **Authenticated** → **Authenticating**: Token refresh initiated
8. **Authenticated** → **Unauthenticated**: Logout or token expiration

### Network Request States
1. **Idle** → **Pending**: Request initiated
2. **Pending** → **Success**: Successful response received
3. **Pending** → **Network Error**: Connection failed
4. **Pending** → **Server Error**: Server responded with error
5. **Network Error** → **Retrying**: Retry mechanism activated
6. **Retrying** → **Success**: After retry succeeded
7. **Retrying** → **Failure**: Max retries exceeded