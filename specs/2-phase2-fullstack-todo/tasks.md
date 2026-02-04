---

description: "Task list template for feature implementation"
---

# Tasks: Phase II Full-Stack Todo Application

**Input**: Design documents from `/specs/2-phase2-fullstack-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create backend directory structure per implementation plan
- [x] T002 Create frontend directory structure per implementation plan
- [x] T003 [P] Initialize backend requirements.txt with FastAPI, SQLModel, Better Auth dependencies
- [x] T004 [P] Initialize frontend package.json with Next.js, TypeScript, Tailwind CSS dependencies

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T005 Setup database schema and migrations framework in backend/alembic/
- [x] T006 [P] Implement authentication/authorization framework in backend/src/core/auth.py
- [x] T007 [P] Setup API routing and middleware structure in backend/src/app/api/router.py
- [x] T008 Create base models/entities that all stories depend on in backend/src/app/models/user.py and backend/src/app/models/todo.py
- [x] T009 Configure error handling and logging infrastructure in backend/src/app/core/error_handlers.py
- [x] T010 Setup environment configuration management in backend/src/app/core/config.py
- [x] T011 [P] Create frontend authentication context in frontend/src/providers/AuthProvider.tsx
- [x] T012 [P] Create API service layer in frontend/src/lib/api.ts

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Registration and Authentication (Priority: P1) 🎯 MVP

**Goal**: Enable users to register for an account and sign in to access their todos, providing secure access to personal todo lists.

**Independent Test**: Can be fully tested by registering a new user account and signing in with valid credentials, then verifying access to the todo interface.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T013 [P] [US1] Contract test for auth endpoints in backend/tests/contract/test_auth.py
- [x] T014 [P] [US1] Integration test for user registration flow in backend/tests/integration/test_user_registration.py

### Implementation for User Story 1

- [x] T015 [P] [US1] Create User model in backend/src/app/models/user.py
- [x] T016 [P] [US1] Create User schema in backend/src/app/schemas/user.py
- [x] T017 [US1] Implement User service in backend/src/app/services/user_service.py (depends on T015)
- [x] T018 [US1] Implement auth endpoints in backend/src/app/api/endpoints/auth.py (depends on T016, T017)
- [x] T019 [US1] Add validation and error handling to auth endpoints
- [x] T020 [P] [US1] Create sign-up page in frontend/src/app/(auth)/sign-up/page.tsx
- [x] T021 [P] [US1] Create sign-in page in frontend/src/app/(auth)/sign-in/page.tsx
- [x] T022 [US1] Implement auth state handling in frontend/src/providers/AuthProvider.tsx
- [x] T023 [US1] Create auth form components in frontend/src/app/(auth)/components/AuthForm.tsx

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Todo Management (Priority: P1)

**Goal**: Allow authenticated users to create, view, update, and delete their personal todos, as well as mark them as complete or incomplete.

**Independent Test**: Can be fully tested by creating, viewing, updating, deleting, and toggling completion status of todos for an authenticated user.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T024 [P] [US2] Contract test for todo endpoints in backend/tests/contract/test_todos.py
- [x] T025 [P] [US2] Integration test for todo management flow in backend/tests/integration/test_todo_management.py

### Implementation for User Story 2

- [x] T026 [P] [US2] Create Todo model in backend/src/app/models/todo.py
- [x] T027 [P] [US2] Create Todo schema in backend/src/app/schemas/todo.py
- [x] T028 [US2] Implement Todo service in backend/src/app/services/todo_service.py (depends on T026)
- [x] T029 [US2] Implement todo endpoints in backend/src/app/api/endpoints/todos.py (depends on T027, T028)
- [x] T030 [US2] Add validation and error handling to todo endpoints
- [x] T031 [P] [US2] Create todo list page in frontend/src/app/(dashboard)/todos/page.tsx
- [x] T032 [P] [US2] Create todo form component in frontend/src/app/(dashboard)/components/TodoForm.tsx
- [x] T033 [P] [US2] Create todo item component in frontend/src/app/(dashboard)/components/TodoItem.tsx
- [x] T034 [US2] Create todo list component in frontend/src/app/(dashboard)/components/TodoList.tsx (uses T033)
- [x] T035 [US2] Integrate todo functionality with auth state (depends on US1 components)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Secure Access Control (Priority: P2)

**Goal**: Ensure users can only access their own todos and cannot view or modify other users' todos, maintaining privacy and security of user data.

**Independent Test**: Can be tested by having multiple users with their own todos and verifying that each user can only access their own data.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚀️

- [x] T036 [P] [US3] Contract test for access control in backend/tests/contract/test_access_control.py
- [x] T037 [P] [US3] Integration test for multi-user data isolation in backend/tests/integration/test_data_isolation.py

### Implementation for User Story 3

- [x] T038 [P] [US3] Enhance Todo model with user relationship in backend/src/app/models/todo.py
- [x] T039 [US3] Implement user-scoped data access in backend/src/app/services/todo_service.py (depends on T038)
- [x] T040 [US3] Add authorization middleware to protect routes in backend/src/app/api/endpoints/todos.py
- [x] T041 [US3] Update frontend components to handle unauthorized access errors gracefully
- [x] T042 [US3] Add error boundary for unauthorized access in frontend/src/app/providers/ErrorBoundary.tsx

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T043 [P] Documentation updates in docs/
- [x] T044 Code cleanup and refactoring
- [x] T045 Performance optimization across all stories
- [x] T046 [P] Additional unit tests (if requested) in backend/tests/unit/ and frontend/tests/
- [x] T047 Security hardening
- [x] T048 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for auth endpoints in backend/tests/contract/test_auth.py"
Task: "Integration test for user registration flow in backend/tests/integration/test_user_registration.py"

# Launch all models for User Story 1 together:
Task: "Create User model in backend/src/app/models/user.py"
Task: "Create User schema in backend/src/app/schemas/user.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence