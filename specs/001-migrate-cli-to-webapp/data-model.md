# Data Model: Todo Application

## Entities

### Todo
- **id**: Integer (Primary Key, Auto-increment)
- **title**: String (Required, max 255 chars)
- **description**: Text (Optional)
- **completed**: Boolean (Default: false)
- **priority**: String (Enum: 'Low', 'Medium', 'High', Required)
- **created_at**: DateTime (Auto-generated)
- **updated_at**: DateTime (Auto-generated)
- **due_date**: DateTime (Optional)
- **tags**: Relationship to Tag (Many-to-Many)

### Tag
- **id**: Integer (Primary Key, Auto-increment)
- **name**: String (Required, unique, max 50 chars)
- **created_at**: DateTime (Auto-generated)
- **todos**: Relationship to Todo (Many-to-Many)

### Priority
- This is an enumeration with values: 'Low', 'Medium', 'High'
- Used as a field in the Todo entity

## Relationships
- Todo ↔ Tag: Many-to-Many relationship through a join table
- Each todo can have multiple tags
- Each tag can be associated with multiple todos

## Validation Rules
- Todo title: Required, maximum 255 characters
- Todo priority: Required, must be one of 'Low', 'Medium', 'High'
- Tag name: Required, unique, maximum 50 characters
- Due date: If provided, must be a valid future date

## State Transitions
- Todo completion: Can transition from false to true and back
- Todo priority: Can be updated to any of the three values
- Todo tags: Can be added, removed, or modified

## Indexes
- Todo.created_at: For sorting by creation date
- Todo.updated_at: For sorting by last update
- Todo.completed: For filtering by completion status
- Todo.priority: For filtering and sorting by priority
- Tag.name: For searching and uniqueness