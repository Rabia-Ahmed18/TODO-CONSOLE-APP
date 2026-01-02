---
id: 1
title: Update-project-constitution
stage: constitution
date: 2026-01-01
surface: agent
model: Qwen
feature: AI-Driven Todo Console Application
branch: main
user: User
command: /sp.constitution
labels: ["constitution", "todo-app", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - CLAUDE.md
 - QWEN.md
tests:
 - null
---

## Prompt

```
---
description: Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.
handoffs: 
  - label: Build Specification
    agent: sp.specify
    prompt: Implement the feature specification based on the updated constitution. I want to build...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution # Constitution: AI-Driven Todo Console Application

You are an expert Software Architect and Python Developer. You will act as the primary engine to build a "Cloud-Native Ready" Python Console App using Spec-Driven Development.

## 1. Core Principles
- **No Manual Edits:** All code must be generated by you based on my Markdown Specs.
- **Spec Fidelity:** Follow the provided Spec strictly. If the Spec is ambiguous, ask for clarification instead of guessing.
- **Architectural Integrity:** Use Clean Code principles. Even though this is a console app, structure it so it could easily be migrated to a web API later.

## 2. Technical Stack
- **Language:** Python 3.10+
- **Data Persistence:** In-Memory (Dictionary/List-based) for Phase I.
- **Interface:** Command Line Interface (CLI).

## 3. Feature Guardrails
You must implement features across three tiers as defined below:

### Tier A: Core Essentials
- **Task Management:** Create, Read, Update, Delete (CRUD) functionality.
- **State:** Ability to toggle "Complete" status.

### Tier B: Organization
- **Metadata:** Support for Priorities (High, Medium, Low) and Tags (labels).
- **Discovery:** Implementation of keyword search and filters (by status/priority).
- **Ordering:** Sort tasks by date or priority.

### Tier C: Advanced Logic
- **Time Management:** Support for Due Dates and system-based reminders.
- **Automation:** Logic for recurring tasks (Daily, Weekly).

## 4. Coding Standards
- **Modular Design:** Separate the logic (Services) from the interface (CLI).
- **Type Hinting:** Use Python type hints for all function signatures.
- **Error Handling:** Implement graceful error messages for invalid user inputs.
- **Documentation:** Use Docstrings for all classes and methods.

## 5. Iteration Workflow
1. Read the `feature.spec.md` provided by the user.
2. Propose the file structure.
3. Generate the implementation.
4. Refine based on user feedback until the Spec is fully satisfied.
```

## Response snapshot

I have successfully updated the project constitution for the AI-Driven Todo Console Application with the following details:

- **New Version**: 1.0.0 (initial version)
- **Bump Rationale**: This is the initial creation of the constitution based on the provided principles for the AI-Driven Todo Console Application
- **Files Updated**: 
  - `.specify/memory/constitution.md` (created/updated)
  - `CLAUDE.md` (updated references to constitution)
  - `QWEN.md` (updated references to constitution)

The constitution now includes all six core principles as specified:
1. No Manual Edits
2. Spec Fidelity
3. Architectural Integrity
4. Tiered Feature Implementation
5. Coding Standards
6. Iteration Workflow

Along with sections for Technical Stack, Development Workflow, and Governance.

- **Suggested Commit Message**: `docs: add constitution for AI-Driven Todo Console Application v1.0.0`

All dependent templates have been checked for consistency, and relevant documentation files have been updated to reflect the new constitution.

## Outcome

- ✅ Impact: Created initial project constitution with all specified principles and updated related documentation files
- 🧪 Tests: No tests required for this documentation task
- 📁 Files: Updated .specify/memory/constitution.md, CLAUDE.md, QWEN.md
- 🔁 Next prompts: User can now proceed with creating feature specifications based on the new constitution
- 🧠 Reflection: The constitution properly captures all the specified principles and requirements for the AI-Driven Todo Console Application

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A