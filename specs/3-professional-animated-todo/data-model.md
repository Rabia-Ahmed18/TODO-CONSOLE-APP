# Data Model: Professional Animated Todo App

## Overview
This document defines the data models for the Professional Animated Todo Application, extending the existing todo application with additional UI/UX related fields and preferences.

## Entity Extensions

### User (Extended)
Represents a registered user in the system with additional preferences for the professional UI.

**Additional Fields**:
- `theme_preference` (String): User's selected theme ('dark', 'light', 'system') - default: 'dark'
- `animation_preference` (String): Animation settings ('enabled', 'reduced') - default: 'enabled'
- `accessibility_settings` (JSON): User's accessibility preferences

**Validation Rules**:
- All existing user validation rules apply
- Theme preference must be one of the allowed values
- Animation preference must be one of the allowed values

### Task (Extended)
Represents a task/todo item with additional UI/UX related fields.

**No structural changes**: All existing fields remain the same
- `id` (UUID/Integer): Unique identifier for the todo
- `title` (String): Title/description of the todo (required)
- `description` (Text): Detailed description of the todo (optional)
- `is_completed` (Boolean): Whether the todo is completed (default: false)
- `priority` (String): Priority level ('low', 'medium', 'high') (default: 'medium')
- `due_date` (DateTime): Optional deadline for the todo
- `created_at` (DateTime): Timestamp when the todo was created
- `updated_at` (DateTime): Timestamp when the todo was last updated
- `user_id` (UUID/Integer): Foreign key linking to the owning user (required)

**Additional Validation Rules**:
- All existing validation rules apply

## Preferences Entity
New entity to store user-specific UI/UX preferences.

**Fields**:
- `id` (UUID/Integer): Unique identifier for the preference record
- `user_id` (UUID/Integer): Foreign key linking to the user (required)
- `theme` (String): Selected theme ('dark', 'light', 'system') - default: 'dark'
- `animations_enabled` (Boolean): Whether animations are enabled - default: true
- `reduced_motion` (Boolean): Whether to use reduced motion for accessibility - default: false
- `font_size` (String): Preferred font size ('small', 'normal', 'large') - default: 'normal'
- `high_contrast` (Boolean): Whether to enable high contrast mode - default: false
- `created_at` (DateTime): Timestamp when the preference was created
- `updated_at` (DateTime): Timestamp when the preference was last updated

**Validation Rules**:
- User_id must reference an existing user
- Theme must be one of the allowed values
- Font_size must be one of the allowed values

## Relationships

### User → Preferences (One-to-One)
- Each user has one preferences record
- Preferences are deleted when the user is deleted (cascade delete)

### User → Task (One-to-Many)
- A user can own multiple tasks
- Tasks are deleted when the owning user is deleted (cascade delete)
- Tasks can only be accessed by their owner

## State Transitions

### Task State Transitions
- **Active** → **Completed**: When user marks task as complete
- **Completed** → **Active**: When user marks task as incomplete

### Preferences State Transitions
- **Default Settings** → **Custom Settings**: When user modifies preferences
- **Custom Settings** → **Modified Settings**: When user updates preferences

## Indexes
- All existing indexes from the base todo app
- Preferences.user_id: Index for efficient retrieval of user preferences
- Preferences.updated_at: Index for tracking preference changes