# Data Model: Phase II Full-Stack Todo Application

## Overview
This document defines the data models for the Phase II full-stack todo application, including entity definitions, relationships, and validation rules.

## Entity Definitions

### User
Represents a registered user in the system.

**Fields**:
- `id` (UUID/Integer): Unique identifier for the user
- `email` (String): User's email address (unique, required)
- `hashed_password` (String): Hashed password (required)
- `created_at` (DateTime): Timestamp when the user account was created
- `updated_at` (DateTime): Timestamp when the user account was last updated
- `is_active` (Boolean): Whether the user account is active (default: true)

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Password must meet minimum strength requirements (handled by auth system)
- Email and password are required for account creation

**Relationships**:
- One-to-Many: A user can have many todos

### Todo
Represents a task/todo item owned by a user.

**Fields**:
- `id` (UUID/Integer): Unique identifier for the todo
- `title` (String): Title/description of the todo (required)
- `description` (Text): Detailed description of the todo (optional)
- `is_completed` (Boolean): Whether the todo is completed (default: false)
- `created_at` (DateTime): Timestamp when the todo was created
- `updated_at` (DateTime): Timestamp when the todo was last updated
- `user_id` (UUID/Integer): Foreign key linking to the owning user (required)

**Validation Rules**:
- Title is required and must not be empty
- Title must be less than 255 characters
- Description, if provided, must be less than 1000 characters
- User_id must reference an existing user
- Only the owner can modify the todo

**Relationships**:
- Many-to-One: A todo belongs to one user (the owner)

## Relationships

### User → Todo (One-to-Many)
- A user can own multiple todos
- Todos are deleted when the owning user is deleted (cascade delete)
- Todos can only be accessed by their owner

## State Transitions

### Todo State Transitions
- **Active** → **Completed**: When user marks todo as complete
- **Completed** → **Active**: When user marks todo as incomplete

## Indexes
- User.email: Unique index for fast lookup and validation
- Todo.user_id: Index for efficient retrieval of user's todos
- Todo.created_at: Index for sorting and filtering by creation date