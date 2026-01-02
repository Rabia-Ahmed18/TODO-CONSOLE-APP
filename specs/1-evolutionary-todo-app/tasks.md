---

description: "Task list template for feature implementation"
---

# Tasks: Evolutionary Todo Console App

**Input**: Design documents from `/specs/1-evolutionary-todo-app/`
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

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 Initialize Python project with requirements.txt
- [ ] T003 [P] Configure linting and formatting tools (flake8, black)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create Task dataclass in src/models/task.py with all required attributes
- [x] T005 Create TodoManager class in src/services/todo_manager.py with in-memory storage
- [x] T006 Create utility functions for date handling in src/lib/utils.py
- [x] T007 Setup CLI argument parsing in src/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Basic Task Management (Priority: P1) 🎯 MVP

**Goal**: Enable users to create, view, update, and delete tasks so they can manage daily activities effectively.

**Independent Test**: The user can add a task, view it in the list, update its title, and delete it. The app provides feedback for each operation.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T008 [P] [US1] Unit test for Task dataclass in tests/unit/test_task.py
- [x] T009 [P] [US1] Unit test for TodoManager CRUD operations in tests/unit/test_todo_manager.py

### Implementation for User Story 1

- [x] T010 [P] [US1] Implement add_task method in src/services/todo_manager.py
- [x] T011 [P] [US1] Implement list_tasks method in src/services/todo_manager.py
- [x] T012 [US1] Implement update_task method in src/services/todo_manager.py
- [x] T013 [US1] Implement delete_task method in src/services/todo_manager.py
- [x] T014 [US1] Implement complete_task method in src/services/todo_manager.py
- [x] T015 [US1] Create basic CLI commands for CRUD operations in src/cli/main.py
- [x] T016 [US1] Add formatted table display for tasks using tabulate in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task Organization (Priority: P2)

**Goal**: Enable users to organize tasks by priority and tags so they can focus on what's most important.

**Independent Test**: The user can assign priority levels (High, Medium, Low) and tags to tasks, then filter or sort the task list based on these attributes.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T017 [P] [US2] Unit test for priority and tag functionality in tests/unit/test_todo_manager.py

### Implementation for User Story 2

- [x] T018 [P] [US2] Update add_task to accept priority and tags in src/services/todo_manager.py
- [x] T019 [P] [US2] Update update_task to modify priority and tags in src/services/todo_manager.py
- [x] T020 [US2] Implement search_tasks method in src/services/todo_manager.py
- [x] T021 [US2] Implement filter_tasks method in src/services/todo_manager.py
- [x] T022 [US2] Implement sort_tasks method in src/services/todo_manager.py
- [x] T023 [US2] Add CLI commands for filtering, sorting, and tagging in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Intelligent Task Features (Priority: P3)

**Goal**: Enable users to set due dates, receive reminders, and create recurring tasks so they can manage time-sensitive activities effectively.

**Independent Test**: The user can set due dates for tasks, receive reminders for today's tasks, and create recurring tasks that automatically generate new instances when completed.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T024 [P] [US3] Unit test for date handling and validation in tests/unit/test_utils.py
- [x] T025 [P] [US3] Unit test for recurring task logic in tests/unit/test_todo_manager.py

### Implementation for User Story 3

- [x] T026 [P] [US3] Implement date validation in src/lib/utils.py
- [x] T027 [P] [US3] Implement recurring task logic in src/services/todo_manager.py
- [x] T028 [US3] Implement get_due_reminders method in src/services/todo_manager.py
- [x] T029 [US3] Update Task dataclass to handle due_date validation in src/models/task.py
- [x] T030 [US3] Add CLI commands for due dates and recurrence in src/cli/main.py
- [x] T031 [US3] Implement startup reminder check in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T032 [P] Documentation updates in docs/
- [ ] T033 Code cleanup and refactoring
- [ ] T034 Performance optimization across all stories
- [ ] T035 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T036 Security hardening
- [ ] T037 Run quickstart.md validation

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
Task: "Unit test for Task dataclass in tests/unit/test_task.py"
Task: "Unit test for TodoManager CRUD operations in tests/unit/test_todo_manager.py"

# Launch all models for User Story 1 together:
Task: "Implement add_task method in src/services/todo_manager.py"
Task: "Implement list_tasks method in src/services/todo_manager.py"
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