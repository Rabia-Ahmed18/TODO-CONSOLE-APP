# API Contracts: Todo Application

## Base URL
`http://localhost:8000/api/v1` (development)
`https://yourdomain.com/api/v1` (production)

## Authentication
None required (single-user application)

## Common Response Format

### Success Response
```json
{
  "success": true,
  "data": { ... },
  "message": "Optional message"
}
```

### Error Response
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Error message"
  }
}
```

## Endpoints

### Todos

#### GET /todos
**Description**: Retrieve a list of todos with optional filtering and sorting

**Query Parameters**:
- `status` (optional): "completed", "pending", or "all" (default: "all")
- `priority` (optional): "Low", "Medium", "High"
- `search` (optional): Search term to match against title/description
- `sort_by` (optional): "created_at", "updated_at", "priority", "due_date" (default: "created_at")
- `sort_order` (optional): "asc" or "desc" (default: "desc")
- `page` (optional): Page number for pagination (default: 1)
- `limit` (optional): Number of items per page (default: 20, max: 100)

**Response**:
```json
{
  "success": true,
  "data": {
    "todos": [
      {
        "id": 1,
        "title": "Sample todo",
        "description": "Sample description",
        "completed": false,
        "priority": "High",
        "created_at": "2023-10-01T10:00:00Z",
        "updated_at": "2023-10-01T10:00:00Z",
        "due_date": "2023-10-15T00:00:00Z",
        "tags": [
          {
            "id": 1,
            "name": "work"
          }
        ]
      }
    ],
    "pagination": {
      "page": 1,
      "limit": 20,
      "total": 1,
      "total_pages": 1
    }
  }
}
```

#### POST /todos
**Description**: Create a new todo

**Request Body**:
```json
{
  "title": "New todo",
  "description": "Todo description (optional)",
  "priority": "Medium",
  "due_date": "2023-12-31T23:59:59Z (optional)",
  "tag_ids": [1, 2] (optional)
}
```

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "New todo",
    "description": "Todo description",
    "completed": false,
    "priority": "Medium",
    "created_at": "2023-10-01T10:00:00Z",
    "updated_at": "2023-10-01T10:00:00Z",
    "due_date": "2023-12-31T23:59:59Z",
    "tags": [
      {
        "id": 1,
        "name": "work"
      },
      {
        "id": 2,
        "name": "important"
      }
    ]
  }
}
```

#### GET /todos/{id}
**Description**: Retrieve a specific todo by ID

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Sample todo",
    "description": "Sample description",
    "completed": false,
    "priority": "High",
    "created_at": "2023-10-01T10:00:00Z",
    "updated_at": "2023-10-01T10:00:00Z",
    "due_date": "2023-10-15T00:00:00Z",
    "tags": [
      {
        "id": 1,
        "name": "work"
      }
    ]
  }
}
```

#### PUT /todos/{id}
**Description**: Update an existing todo

**Request Body**:
```json
{
  "title": "Updated todo title",
  "description": "Updated description (optional)",
  "completed": true,
  "priority": "Low",
  "due_date": "2023-12-31T23:59:59Z (optional)",
  "tag_ids": [1, 3] (optional)
}
```

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Updated todo title",
    "description": "Updated description",
    "completed": true,
    "priority": "Low",
    "created_at": "2023-10-01T10:00:00Z",
    "updated_at": "2023-10-02T15:30:00Z",
    "due_date": "2023-12-31T23:59:59Z",
    "tags": [
      {
        "id": 1,
        "name": "work"
      },
      {
        "id": 3,
        "name": "personal"
      }
    ]
  }
}
```

#### DELETE /todos/{id}
**Description**: Delete a specific todo

**Response**:
```json
{
  "success": true,
  "data": {
    "message": "Todo deleted successfully"
  }
}
```

#### PATCH /todos/{id}/toggle
**Description**: Toggle the completion status of a todo

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "completed": true
  }
}
```

### Tags

#### GET /tags
**Description**: Retrieve a list of all tags

**Response**:
```json
{
  "success": true,
  "data": {
    "tags": [
      {
        "id": 1,
        "name": "work",
        "created_at": "2023-10-01T10:00:00Z"
      },
      {
        "id": 2,
        "name": "personal",
        "created_at": "2023-10-01T10:00:00Z"
      }
    ]
  }
}
```

#### POST /tags
**Description**: Create a new tag

**Request Body**:
```json
{
  "name": "new tag"
}
```

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 3,
    "name": "new tag",
    "created_at": "2023-10-01T10:00:00Z"
  }
}
```

## Error Codes

- `TODO_NOT_FOUND`: The requested todo does not exist
- `TAG_NOT_FOUND`: The requested tag does not exist
- `VALIDATION_ERROR`: Request data failed validation
- `INTERNAL_ERROR`: An unexpected server error occurred