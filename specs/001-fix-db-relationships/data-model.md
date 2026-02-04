# Data Model: Todo-Tag Relationship Fix

## 1. Entity Definitions

### 1.1 Todo Entity
- **id**: Integer (Primary Key, Auto-generated)
- **title**: String (Required, min_length=1, max_length=255)
- **description**: String (Optional, max_length=1000)
- **completed**: Boolean (Default: false)
- **priority**: Enum (Low, Medium, High) (Default: Medium)
- **due_date**: DateTime (Optional)
- **created_at**: DateTime (Auto-generated)
- **updated_at**: DateTime (Auto-generated, updates on change)
- **user_id**: Integer (Foreign Key to users.id)
- **tags**: Relationship to Tag entities (Many-to-Many via TodoTagLink)

### 1.2 Tag Entity
- **id**: Integer (Primary Key, Auto-generated)
- **name**: String (Required, min_length=1, max_length=50, unique)
- **created_at**: DateTime (Auto-generated)
- **todos**: Relationship to Todo entities (Many-to-Many via TodoTagLink)

### 1.3 TodoTagLink Entity (Junction Table)
- **todo_id**: Integer (Foreign Key to todos.id, Composite PK)
- **tag_id**: Integer (Foreign Key to tags.id, Composite PK)

## 2. Relationship Specifications

### 2.1 Todo to Tags
- **Type**: Many-to-Many
- **Through**: TodoTagLink table
- **Loading Strategy**: Lazy loading for individual requests, Selective eager loading for list endpoints
- **Serialization**: Excluded from JSON output to prevent circular references

### 2.2 Tag to Todos
- **Type**: Many-to-Many
- **Through**: TodoTagLink table
- **Loading Strategy**: Lazy loading for individual requests
- **Serialization**: Excluded from JSON output to prevent circular references

## 3. Validation Rules

### 3.1 Todo Validation
- Title must be 1-255 characters
- Description must be 0-1000 characters if provided
- Priority must be one of "Low", "Medium", "High"
- Due date must be a valid future or past date if provided

### 3.2 Tag Validation
- Name must be 1-50 characters
- Name must be unique across all tags
- Name cannot be empty or just whitespace

## 4. State Transitions

### 4.1 Todo State Transitions
- **Created**: New todo with completed=false
- **Updated**: Any field can be modified except id and user_id
- **Completed**: Toggle completed status via PATCH /todos/{id}/toggle-complete
- **Deleted**: Removed from database via DELETE /todos/{id}

## 5. API Response Schema Separation

### 5.1 Database Models (SQLModel)
- Include relationships for internal ORM operations
- Use back_populates for bidirectional access in code
- Exclude from direct JSON serialization

### 5.2 API Response Models (Pydantic)
- Flat structures without circular references
- Include only necessary fields for API responses
- Separate schemas for different operations (Create, Read, Update)

## 6. Performance Considerations

### 6.1 Query Optimization
- Use selectinload for efficient bulk loading of related tags
- Implement pagination for list endpoints
- Cache frequently accessed tags
- Index foreign keys for faster joins