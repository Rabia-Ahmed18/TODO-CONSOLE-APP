---
id: 1
title: Implementation-plan
stage: plan
date: 2026-01-01
surface: agent
model: Qwen
feature: 1-evolutionary-todo-app
branch: 1-evolutionary-todo-app
user: User
command: /sp.plan
labels: ["plan", "todo-app", "implementation"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-evolutionary-todo-app/plan.md
 - specs/1-evolutionary-todo-app/research.md
 - specs/1-evolutionary-todo-app/data-model.md
 - specs/1-evolutionary-todo-app/quickstart.md
 - specs/1-evolutionary-todo-app/contracts/todo-cli-contract.md
tests:
 - null
---

## Prompt

```
---
description: Execute the implementation planning workflow using the plan template to generate design artifacts.
handoffs: 
  - label: Create Tasks
    agent: sp.tasks
    prompt: Break the plan into tasks
    send: true
  - label: Create Checklist
    agent: sp.checklist
    prompt: Create a checklist for the following domain...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/bash/setup-plan.sh --json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/bash/update-agent-context.sh qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

---

/sp.plan Step 1: Project Scaffolding & Core Model
Goal: Setup the basic structure and data schema.

Tasks:

Define the Task dataclass with attributes: id, title, status, priority, tags, due_date, is_recurring, and recurrence_interval.

Create TodoManager class to handle an in-memory list.

Logic: Ensure IDs auto-increment.

Step 2: Basic CRUD (The Foundation)
Goal: Implement essential task management.

Tasks:

add_task(title): Default status to "Pending".

list_tasks(): Print a clean, formatted table (use tabulate if allowed, or simple string formatting).

update_task(id, title): Modify existing entries.

delete_task(id): Remove by ID with a confirmation message.

complete_task(id): Toggle status to "Completed".

Step 3: Intermediate Features (Organization)
Goal: Add metadata and discovery tools.

Tasks:

Priority/Tags: Update add and update methods to accept --priority (High/Med/Low) and --tags (list).

Search: Implement Case-insensitive partial matching across titles and tags.

Filter/Sort: Create logic to view only "Pending" tasks or sort by priority level.

Step 4: Advanced Intelligence (Date & Recurrence)
Goal: Implement time-based logic and automation.

Tasks:

Date Handling: Implement format YYYY-MM-DD HH:MM. Add validation to reject past dates for new tasks.

Reminders: Create a check_reminders() function that runs at startup to list tasks due within the next 24 hours.

Recurrence Logic (Option A): * When a recurring task is completed, mark the original as "Completed" and set its is_recurring to False.

Automatically generate a new task instance with the due_date incremented (Daily/Weekly).

Step 5: Interactive CLI Loop
Goal: Create the user interface.

Tasks:

Implement a while True loop to accept user commands.

Add a "Help" command explaining the syntax.

Ensure graceful exit and basic error handling (e.g., entering text where a Task ID is expected).
```

## Response snapshot

I've completed the implementation planning for the Evolutionary Todo Console App. Here's what was created:

1. **plan.md**: Implementation plan with technical context, constitution check, and project structure
2. **research.md**: Research findings on technology decisions and unknowns resolution
3. **data-model.md**: Detailed entity definitions for Task and TodoManager
4. **quickstart.md**: Quickstart guide for setting up and using the application
5. **contracts/todo-cli-contract.md**: API contracts defining command interface and data contracts

The plan follows the constitution principles:
- No Manual Edits: All code will be generated based on specs
- Spec Fidelity: Following the provided spec strictly
- Architectural Integrity: Using clean code principles with potential for web API migration
- Tiered Feature Implementation: Implementing features in three phases (Core → Organization → Intelligence)
- Coding Standards: Using modular design, type hinting, error handling, and docstrings
- Iteration Workflow: Following the read-proposal-generate-refine cycle

The project structure includes proper separation of concerns with models, services, CLI interface, and utilities. The data model defines the Task entity with all required attributes and the TodoManager service with appropriate methods.

## Outcome

- ✅ Impact: Created comprehensive implementation plan with all required design artifacts
- 🧪 Tests: No tests required for this planning task
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md, contracts/todo-cli-contract.md
- 🔁 Next prompts: User can now proceed with creating tasks using /sp.tasks
- 🧠 Reflection: The plan provides a clear roadmap for implementing the Evolutionary Todo Console App

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A