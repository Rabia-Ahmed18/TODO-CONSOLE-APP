# Tasks: Fix Database Relationships for Todo-Tag Many-to-Many Association

## Feature Overview
This project addresses database query hanging issues caused by circular references in the Many-to-Many relationship between Todo and Tag entities via the TodoTagLink table. The current implementation causes deadlocks when accessing the /tags and /todos endpoints, preventing the TodoForm component from fetching necessary data.

## Implementation Strategy
The implementation follows a phased approach focusing on separating database models from API response schemas to prevent circular serialization, optimizing queries to prevent deadlocks, and maintaining backward compatibility with existing API contracts.

### MVP Scope
The minimum viable product will include the fix for the circular reference issue in the models and the basic functionality to fetch todos and tags without timeouts.

### Incremental Delivery
Each user story represents a complete, independently testable increment that builds upon the previous work.

## Dependencies
- User Story 1 (Basic Fix) must be completed before User Story 2 (Enhanced Features)
- Foundational tasks must be completed before any user story tasks

## Parallel Execution Opportunities
- Model updates can be done in parallel with schema updates [P]
- Service layer updates can be done in parallel with endpoint updates [P]
- Frontend validation can be done in parallel with backend testing [P]

---

## Phase 1: Setup
Focus: Project initialization and environment setup

- [ ] T001 Create feature branch for database relationship fixes
- [ ] T002 [P] Set up backup of current database schema
- [ ] T003 [P] Document current performance baselines for /tags and /todos endpoints

## Phase 2: Foundational
Focus: Blocking prerequisites for all user stories

- [ ] T004 Update project constitution with relationship handling best practices
- [ ] T005 [P] Create base API response schemas (TodoBase, TagBase) in src/app/schemas/todo.py
- [ ] T006 [P] Create base API response schemas (TodoBase, TagBase) in src/app/schemas/tag.py
- [ ] T007 Create TodoRead and TagRead schemas excluding circular references in src/app/schemas/
- [ ] T008 Create TodoReadMinimal and TagReadMinimal schemas for list endpoints in src/app/schemas/
- [ ] T009 Create TodoCreate and TagCreate schemas in src/app/schemas/

## Phase 3: [US1] Fix Circular Serialization in Models
Focus: Resolve the core issue of circular references in the data models

**Story Goal**: Update Todo and Tag models to prevent circular serialization during JSON output

**Independent Test Criteria**: 
- GET /api/v1/tags returns 200 OK without hanging
- GET /api/v1/todos returns 200 OK without hanging
- No circular reference errors during serialization

- [ ] T010 [US1] Update Todo model to use lazy loading for tags relationship in src/app/models/todo.py
- [ ] T011 [US1] Update Tag model to use lazy loading for todos relationship in src/app/models/tag.py
- [ ] T012 [US1] [P] Modify TodoTagLink model to ensure proper indexing in src/app/models/base.py
- [ ] T013 [US1] [P] Update Todo model to exclude tags from default serialization
- [ ] T014 [US1] [P] Update Tag model to exclude todos from default serialization
- [ ] T015 [US1] Test model changes with simple queries to verify no circular serialization
- [ ] T016 [US1] Verify that relationships still function internally for ORM operations

## Phase 4: [US2] Optimize Service Layer Queries
Focus: Update the service layer to use optimized queries that prevent deadlocks

**Story Goal**: Update TodoService to use efficient loading strategies and prevent query deadlocks

**Independent Test Criteria**:
- Service layer can retrieve todos with associated tags efficiently
- Service layer can retrieve tags with associated todos efficiently
- No query timeouts occur during service operations

- [ ] T017 [US2] Update TodoService.get_todos to use selectinload for efficient tag loading
- [ ] T018 [US2] [P] Update TodoService.get_todo_by_id to properly handle tag relationships
- [ ] T019 [US2] [P] Update TodoService.create_todo to handle tag associations properly
- [ ] T020 [US2] [P] Update TodoService.update_todo to handle tag updates properly
- [ ] T021 [US2] Update TodoService.get_tags to avoid circular references
- [ ] T022 [US2] Add proper error handling for database operations in TodoService
- [ ] T023 [US2] Test service layer performance with multiple concurrent requests

## Phase 5: [US3] Update API Endpoints
Focus: Update the API endpoints to use the new schemas and optimized queries

**Story Goal**: Update API endpoints to use new schemas and optimized service methods

**Independent Test Criteria**:
- GET /api/v1/tags returns tags within 1 second
- GET /api/v1/todos returns todos with tags within 2 seconds
- POST /api/v1/todos creates todos with tags within 2 seconds
- POST /api/v1/tags creates tags within 1 second

- [ ] T024 [US3] Update GET /api/v1/todos endpoint to use optimized queries from TodoService
- [ ] T025 [US3] [P] Update GET /api/v1/tags endpoint to avoid circular references
- [ ] T026 [US3] [P] Update POST /api/v1/todos endpoint to handle tag associations properly
- [ ] T027 [US3] [P] Update POST /api/v1/tags endpoint to use new schemas
- [ ] T028 [US3] Update PUT /api/v1/todos/{id} endpoint to handle tag updates properly
- [ ] T029 [US3] Update response models to use new API schemas (TodoRead, TagRead)
- [ ] T030 [US3] Test all endpoints for proper response times (<2 seconds)

## Phase 6: [US4] Frontend Integration and Validation
Focus: Ensure the TodoForm component can successfully fetch data

**Story Goal**: Verify that the TodoForm can fetch tags and todos without timeouts

**Independent Test Criteria**:
- TodoForm can successfully fetch tags without timeouts
- TodoForm can display todos with associated tags
- No timeout errors occur when using the TodoForm

- [ ] T031 [US4] Verify TodoForm can successfully fetch tags from updated API
- [ ] T032 [US4] [P] Test creating todos with tags through the TodoForm
- [ ] T033 [US4] [P] Test viewing todos with associated tags in the UI
- [ ] T034 [US4] Confirm no timeout errors occur during normal TodoForm usage
- [ ] T035 [US4] Update frontend API calls if response format has changed
- [ ] T036 [US4] Test concurrent access to endpoints from frontend

## Phase 7: [US5] Performance Testing and Optimization
Focus: Ensure system meets performance requirements under load

**Story Goal**: Verify system performance meets requirements with multiple concurrent users

**Independent Test Criteria**:
- System supports 100 concurrent users accessing todo/tag endpoints
- All endpoints respond within performance requirements under load
- No database query hangs occur during load testing

- [ ] T037 [US5] Measure response times for all affected endpoints under normal load
- [ ] T038 [US5] [P] Verify no database connections remain open after requests complete
- [ ] T039 [US5] [P] Test concurrent access to endpoints (simulating 100 users)
- [ ] T040 [US5] Run performance tests to confirm system stability under load
- [ ] T041 [US5] Optimize any remaining performance bottlenecks
- [ ] T042 [US5] Document final performance metrics

## Phase 8: Polish & Cross-Cutting Concerns
Focus: Final validation and documentation

- [ ] T043 Update API documentation to reflect schema changes
- [ ] T044 [P] Add error handling middleware to catch database hang-ups
- [ ] T045 [P] Update README with any changes to the API contract
- [ ] T046 [P] Create migration guide for any breaking changes
- [ ] T047 Final testing of all endpoints to confirm they meet success criteria
- [ ] T048 Verify existing authentication system remains functional
- [ ] T049 Clean up temporary files and finalize implementation