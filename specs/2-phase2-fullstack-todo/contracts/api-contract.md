# API Contract: Todo Application Backend

## Overview
This document defines the REST API contracts for the Phase II full-stack todo application.

## Base URL
`https://api.todoapp.com/v1` (production)
`http://localhost:8000/v1` (development)

## Authentication
All endpoints except authentication endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Common Response Format

### Success Response
```json
{
  "success": true,
  "data": { /* response data */ },
  "message": "Optional message"
}
```

### Error Response
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message"
  }
}
```

## Endpoints

### Authentication Endpoints

#### POST /auth/register
Register a new user account.

**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response (201 Created)**:
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "uuid-string",
      "email": "user@example.com",
      "created_at": "2023-01-01T00:00:00Z"
    },
    "access_token": "jwt-token-string"
  }
}
```

**Validation Errors**:
- 400: Invalid email format
- 400: Password too weak
- 409: Email already registered

#### POST /auth/login
Authenticate a user and return an access token.

**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response (200 OK)**:
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "uuid-string",
      "email": "user@example.com",
      "created_at": "2023-01-01T00:00:00Z"
    },
    "access_token": "jwt-token-string"
  }
}
```

**Authentication Errors**:
- 401: Invalid credentials

#### POST /auth/logout
Logout the current user (invalidate the token).

**Headers**:
```
Authorization: Bearer <valid_jwt_token>
```

**Response (200 OK)**:
```json
{
  "success": true,
  "message": "Successfully logged out"
}
```

### Todo Endpoints

#### GET /todos
Retrieve all todos for the authenticated user.

**Headers**:
```
Authorization: Bearer <valid_jwt_token>
```

**Query Parameters**:
- `limit` (integer, optional): Number of todos to return (default: 10, max: 100)
- `offset` (integer, optional): Number of todos to skip (default: 0)
- `completed` (boolean, optional): Filter by completion status
- `sort_by` (string, optional): Field to sort by ('created_at', 'updated_at', 'title')
- `order` (string, optional): Sort order ('asc', 'desc')

**Response (200 OK)**:
```json
{
  "success": true,
  "data": {
    "todos": [
      {
        "id": "uuid-string",
        "title": "Complete project",
        "description": "Finish the todo application",
        "is_completed": false,
        "created_at": "2023-01-01T00:00:00Z",
        "updated_at": "2023-01-01T00:00:00Z",
        "user_id": "uuid-string"
      }
    ],
    "total_count": 1,
    "limit": 10,
    "offset": 0
  }
}
```

#### POST /todos
Create a new todo for the authenticated user.

**Headers**:
```
Authorization: Bearer <valid_jwt_token>
```

**Request Body**:
```json
{
  "title": "New todo item",
  "description": "Detailed description of the todo (optional)"
}
```

**Response (201 Created)**:
```json
{
  "success": true,
  "data": {
    "todo": {
      "id": "uuid-string",
      "title": "New todo item",
      "description": "Detailed description of the todo (optional)",
      "is_completed": false,
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-01T00:00:00Z",
      "user_id": "uuid-string"
    }
  }
}
```

**Validation Errors**:
- 400: Title is required and cannot be empty

#### GET /todos/{id}
Retrieve a specific todo by ID.

**Headers**:
```
Authorization: Bearer <valid_jwt_token>
```

**Parameters**:
- `id` (path): UUID of the todo to retrieve

**Response (200 OK)**:
```json
{
  "success": true,
  "data": {
    "todo": {
      "id": "uuid-string",
      "title": "Existing todo",
      "description": "Description of the todo",
      "is_completed": true,
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-02T00:00:00Z",
      "user_id": "uuid-string"
    }
  }
}
```

**Authorization Errors**:
- 404: Todo not found (or not owned by user)
- 403: User not authorized to access this todo

#### PUT /todos/{id}
Update an existing todo.

**Headers**:
```
Authorization: Bearer <valid_jwt_token>
```

**Parameters**:
- `id` (path): UUID of the todo to update

**Request Body**:
```json
{
  "title": "Updated todo title",
  "description": "Updated description (optional)",
  "is_completed": true
}
```

**Response (200 OK)**:
```json
{
  "success": true,
  "data": {
    "todo": {
      "id": "uuid-string",
      "title": "Updated todo title",
      "description": "Updated description (optional)",
      "is_completed": true,
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-03T00:00:00Z",
      "user_id": "uuid-string"
    }
  }
}
```

**Validation Errors**:
- 400: Title is required and cannot be empty
- 404: Todo not found (or not owned by user)
- 403: User not authorized to access this todo

#### PATCH /todos/{id}/toggle-complete
Toggle the completion status of a todo.

**Headers**:
```
Authorization: Bearer <valid_jwt_token>
```

**Parameters**:
- `id` (path): UUID of the todo to update

**Response (200 OK)**:
```json
{
  "success": true,
  "data": {
    "todo": {
      "id": "uuid-string",
      "title": "Existing todo",
      "description": "Description of the todo",
      "is_completed": true,  // Toggled from previous state
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-03T00:00:00Z",
      "user_id": "uuid-string"
    }
  }
}
```

**Authorization Errors**:
- 404: Todo not found (or not owned by user)
- 403: User not authorized to access this todo

#### DELETE /todos/{id}
Delete a specific todo.

**Headers**:
```
Authorization: Bearer <valid_jwt_token>
```

**Parameters**:
- `id` (path): UUID of the todo to delete

**Response (200 OK)**:
```json
{
  "success": true,
  "message": "Todo deleted successfully"
}
```

**Authorization Errors**:
- 404: Todo not found (or not owned by user)
- 403: User not authorized to access this todo

## Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| AUTH_001 | 401 | Unauthorized - Invalid or missing token |
| AUTH_002 | 403 | Forbidden - Insufficient permissions |
| AUTH_003 | 409 | Conflict - Resource already exists |
| VALIDATION_001 | 400 | Bad Request - Validation error |
| RESOURCE_001 | 404 | Not Found - Resource does not exist |
| SERVER_001 | 500 | Internal Server Error - Unexpected error |