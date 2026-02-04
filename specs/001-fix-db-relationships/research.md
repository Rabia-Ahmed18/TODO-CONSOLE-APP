# Research Findings: Database Relationship Issues

## 1. Current Model Analysis

### 1.1 Todo Model (`src/app/models/todo.py`)
- Todo model has a relationship with Tag through TodoTagLink
- Uses `back_populates="todos"` which creates bidirectional reference
- Potential circular reference when serializing with tags

### 1.2 Tag Model (`src/app/models/tag.py`)
- Tag model has a relationship with Todo through TodoTagLink
- Uses `back_populates="tags"` which creates bidirectional reference
- Potential circular reference when serializing with todos

### 1.3 TodoTagLink Model (`src/app/models/base.py`)
- Junction table for many-to-many relationship
- Contains `todo_id` and `tag_id` as composite primary keys

## 2. Identified Issues

### 2.1 Circular Reference Issue
When serializing a Todo object that includes tags, and each tag includes its todos, this creates an infinite loop during JSON serialization.

### 2.2 Query Performance Issue
The current implementation likely uses eager loading strategies that cause complex JOIN operations, leading to deadlocks when multiple relationships are accessed simultaneously.

## 3. Best Practices for SQLModel Relationships

### 3.1 Avoid Circular Serialization
- Use separate Pydantic schemas for API responses
- Exclude related objects in recursive structures
- Implement "shallow" representations for related entities

### 3.2 Optimal Loading Strategies
- Use lazy loading for relationships that aren't always needed
- Use selectinload/joinedload for efficient bulk loading when needed
- Avoid N+1 query problems with proper eager loading

## 4. Recommended Approach

### 4.1 Model Separation
- Keep SQLModel database models separate from API response schemas
- Create TodoRead, TodoCreate, TodoUpdate schemas
- Create TagRead, TagCreate schemas
- Create shallow versions (without related objects) for list endpoints

### 4.2 Relationship Handling
- Modify back_populates to avoid circular serialization
- Use custom serialization methods when bidirectional access is needed
- Implement proper lazy loading strategies

## 5. Implementation Plan

1. Create separate API schemas that don't include circular references
2. Update the Todo and Tag models to prevent circular serialization
3. Update service layer to use optimized queries
4. Update endpoints to use the new schemas
5. Test performance improvements