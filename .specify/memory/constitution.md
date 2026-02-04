# Project Constitution: AI-Driven Todo Console Application

## Project Overview
This is a full-stack todo application featuring a Next.js frontend and a FastAPI backend with SQLModel ORM. The application allows users to manage todos with tagging capabilities, authentication, and real-time updates.

## Technical Stack
- **Frontend**: Next.js 14+, React, TypeScript
- **Backend**: FastAPI, SQLModel (Pydantic + SQLAlchemy), Python 3.12+
- **Database**: SQLite (with potential to migrate to PostgreSQL)
- **Authentication**: JWT-based authentication
- **Real-time Updates**: WebSocket connections for live updates
- **Deployment**: Containerized with Docker (potential)

## Architecture
- **Frontend Architecture**: Next.js app directory structure with React Server Components, Client Components, and Server Actions
- **Backend Architecture**: FastAPI with dependency injection, SQLModel for database modeling, and service layer pattern
- **Data Flow**: Next.js frontend communicates with FastAPI backend via REST API calls with JWT authentication

## Code Quality Standards
- Follow Python PEP 8 style guidelines for backend code
- Use TypeScript for type safety in frontend components
- Implement proper error handling with appropriate HTTP status codes
- Write comprehensive docstrings for all functions and classes
- Use meaningful variable and function names
- Follow the principle of separation of concerns

## Security Considerations
- All API endpoints require JWT authentication except public routes
- Passwords are hashed using bcrypt
- Input validation is performed on both frontend and backend
- SQL injection prevention through parameterized queries in SQLModel
- XSS prevention through proper output encoding

## Performance Requirements
- All endpoints should respond within 2 seconds
- Database queries should be optimized with proper indexing
- Efficient data fetching with pagination for large datasets
- Caching strategies for frequently accessed data

## Testing Standards
- Unit tests for all service layer functions
- Integration tests for API endpoints
- End-to-end tests for critical user flows
- Test coverage should be maintained above 80%

## Deployment Guidelines
- Environment-specific configurations using .env files
- Database migrations using Alembic
- Health checks for monitoring
- Logging for debugging and monitoring

## Key Entities
- **User**: Authentication and authorization entity
- **Todo**: Main task entity with title, description, completion status, priority, due date
- **Tag**: Categorization entity for grouping todos
- **TodoTagLink**: Junction table for many-to-many relationship between Todo and Tag

## Relationship Patterns
- User owns multiple Todos (one-to-many)
- Todo can have multiple Tags and vice versa (many-to-many via TodoTagLink)
- Proper lazy loading strategies to prevent circular serialization issues
- Separate database models from API response schemas to prevent circular serialization
- Use selectinload/joinedload for efficient bulk loading when needed
- Avoid N+1 query problems with proper eager loading
- Exclude related objects in recursive structures to prevent infinite loops

## API Design Principles
- RESTful API design with consistent endpoint patterns
- Standard HTTP status codes
- Consistent response format with success/error indicators
- Proper pagination for list endpoints
- Input validation with detailed error messages

## Error Handling
- Centralized error handling with custom exception handlers
- Consistent error response format
- Appropriate HTTP status codes for different error types
- Detailed error messages for debugging without exposing sensitive information

## Maintenance and Evolution
- Clear separation between data models and API response schemas
- Backward-compatible API changes
- Comprehensive logging for troubleshooting
- Regular dependency updates with security scanning
- Documentation for all major components and workflows