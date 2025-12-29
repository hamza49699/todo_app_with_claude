# Tasks: In-Memory Console Todo App

**Input**: Design documents from `/specs/001-in-memory-console/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Phase 1 uses manual testing only - no automated test tasks included per specification

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- All source code under `/src` directory per constitution

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create `/src` directory structure with `__init__.py`, prepare for modules
- [x] T002 [P] Create `pyproject.toml` with UV configuration for Python 3.13+
- [x] T003 [P] Create `README.md` with project overview, setup instructions, and usage examples
- [x] T004 [P] Create `.gitignore` for Python project (ignore `__pycache__`, `.pyc`, etc.)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data model and storage infrastructure that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 [P] Create Task dataclass in `src/models.py` with id, title, description, status fields
- [x] T006 [P] Add helper methods to Task: `is_complete()` and `display_status()` in `src/models.py`
- [x] T007 Create TaskStorage class in `src/storage.py` with `__init__`, `_tasks` list, and `_next_id` counter
- [x] T008 [P] Implement `add()` method in TaskStorage (`src/storage.py`) for creating tasks with auto-assigned IDs
- [x] T009 [P] Implement `get()` method in TaskStorage (`src/storage.py`) for retrieving task by ID
- [x] T010 [P] Implement `get_all()` method in TaskStorage (`src/storage.py`) for listing all tasks
- [x] T011 [P] Implement `update()` method in TaskStorage (`src/storage.py`) for updating task fields
- [x] T012 [P] Implement `remove()` method in TaskStorage (`src/storage.py`) for deleting tasks
- [x] T013 [P] Implement `count()` method in TaskStorage (`src/storage.py`) for counting tasks
- [x] T014 Create module-level TaskStorage singleton in `src/operations.py` as `_storage`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can create tasks with title/description and view them in a list

**Independent Test**: Launch app, create task "Buy groceries", list tasks, verify ID 1 with status "incomplete" appears

### Implementation for User Story 1

- [x] T015 [P] [US1] Implement `create_task()` function in `src/operations.py` with title validation
- [x] T016 [P] [US1] Implement `list_tasks()` function in `src/operations.py` returning all tasks
- [x] T017 [P] [US1] Implement `get_task()` function in `src/operations.py` for retrieving single task
- [x] T018 [P] [US1] Implement `task_count()` function in `src/operations.py` for task count
- [x] T019 [US1] Create `display_menu()` function in `src/main.py` showing 6 menu options
- [x] T020 [US1] Create `display_tasks()` function in `src/main.py` with formatted table output
- [x] T021 [US1] Create `get_string_input()` helper in `src/main.py` with validation and cancel support
- [x] T022 [US1] Implement `handle_create()` function in `src/main.py` for create task flow
- [x] T023 [US1] Implement `handle_list()` function in `src/main.py` for list tasks flow
- [x] T024 [US1] Create `main()` function in `src/main.py` with menu loop and choices 1, 2, 6
- [x] T025 [US1] Add `if __name__ == "__main__"` block with try-except in `src/main.py`
- [x] T026 [US1] Test User Story 1: Create tasks with title only, title+description, list tasks, verify display

**Checkpoint**: User Story 1 (Create and View) is fully functional - test independently before proceeding

---

## Phase 4: User Story 2 - Mark Tasks Complete (Priority: P2)

**Goal**: Users can toggle task completion status and see status indicators in list

**Independent Test**: Create 2-3 tasks, toggle one to complete, list tasks, verify status changed to [x]

### Implementation for User Story 2

- [ ] T027 [P] [US2] Implement `toggle_task_status()` function in `src/operations.py` to flip status
- [ ] T028 [US2] Create `get_int_input()` helper in `src/main.py` with validation and cancel support
- [ ] T029 [US2] Implement `handle_toggle()` function in `src/main.py` for toggle status flow
- [ ] T030 [US2] Add menu choice 5 (Toggle Task Status) to main loop in `src/main.py`
- [ ] T031 [US2] Update `display_tasks()` in `src/main.py` to show distinct complete vs incomplete tasks
- [ ] T032 [US2] Test User Story 2: Create tasks, toggle status, verify [x] appears, toggle back to [ ]

**Checkpoint**: User Story 2 (Toggle Status) is fully functional - test independently

---

## Phase 5: User Story 3 - Edit Task Details (Priority: P3)

**Goal**: Users can update task title, description, or status by providing task ID

**Independent Test**: Create task "Buy milk", update title to "Buy organic milk and bread", verify change

### Implementation for User Story 3

- [ ] T033 [P] [US3] Implement `update_task()` function in `src/operations.py` with field validation
- [ ] T034 [US3] Implement `handle_update()` function in `src/main.py` for update task flow
- [ ] T035 [US3] Show current task values in `handle_update()` before prompting for new values
- [ ] T036 [US3] Add status update prompts (keep/complete/incomplete) to `handle_update()` in `src/main.py`
- [ ] T037 [US3] Add menu choice 3 (Update Task) to main loop in `src/main.py`
- [ ] T038 [US3] Test User Story 3: Update title only, description only, status only, multiple fields

**Checkpoint**: User Story 3 (Update Tasks) is fully functional - test independently

---

## Phase 6: User Story 4 - Remove Unwanted Tasks (Priority: P4)

**Goal**: Users can delete tasks by ID with confirmation to maintain list hygiene

**Independent Test**: Create 3 tasks, delete ID 2, list tasks, verify only IDs 1 and 3 remain

### Implementation for User Story 4

- [ ] T039 [P] [US4] Implement `delete_task()` function in `src/operations.py` returning bool
- [ ] T040 [US4] Implement `handle_delete()` function in `src/main.py` with confirmation prompt
- [ ] T041 [US4] Show task details before confirmation in `handle_delete()` in `src/main.py`
- [ ] T042 [US4] Add yes/no confirmation logic to `handle_delete()` in `src/main.py`
- [ ] T043 [US4] Add menu choice 4 (Delete Task) to main loop in `src/main.py`
- [ ] T044 [US4] Test User Story 4: Delete with yes confirmation, decline with no, invalid task ID error

**Checkpoint**: User Story 4 (Delete Tasks) is fully functional - test independently

---

## Phase 7: User Story 5 - Exit Application (Priority: P5)

**Goal**: Users can exit gracefully with data loss warning and clean shutdown

**Independent Test**: Perform operations, select exit, verify clean termination with goodbye message

### Implementation for User Story 5

- [ ] T045 [US5] Implement exit logic in main loop (menu choice 6) with goodbye message in `src/main.py`
- [ ] T046 [US5] Add KeyboardInterrupt handler to `if __name__ == "__main__"` block in `src/main.py`
- [ ] T047 [US5] Add generic exception handler with error reporting in `src/main.py`
- [ ] T048 [US5] Add "Press Enter to continue" pause after each operation in `src/main.py`
- [ ] T049 [US5] Add welcome message with instructions at app start in `src/main.py`
- [ ] T050 [US5] Test User Story 5: Exit via menu, exit via Ctrl+C, verify data loss on restart

**Checkpoint**: User Story 5 (Exit) is fully functional - application lifecycle complete

---

## Phase 8: Polish & Validation

**Purpose**: Final testing, documentation, and edge case handling

- [ ] T051 [P] Add error handling for empty title in `create_task()` (`src/operations.py`)
- [ ] T052 [P] Add error handling for invalid status values in `update_task()` (`src/operations.py`)
- [ ] T053 [P] Add error handling for invalid menu choices in main loop (`src/main.py`)
- [ ] T054 [P] Add error handling for non-numeric task IDs in `get_int_input()` (`src/main.py`)
- [ ] T055 [P] Add friendly message for empty task list in `display_tasks()` (`src/main.py`)
- [ ] T056 [P] Add data loss warning to exit message in `src/main.py`
- [ ] T057 Test edge case: Create task with empty title → verify rejection
- [ ] T058 Test edge case: Update/delete non-existent task ID → verify error message
- [ ] T059 Test edge case: Invalid menu choice → verify re-prompt
- [ ] T060 Test edge case: Non-numeric task ID input → verify error and re-prompt
- [ ] T061 Test edge case: List tasks when empty → verify friendly message
- [ ] T062 Test edge case: Create 20+ tasks → verify performance acceptable
- [ ] T063 Test edge case: Whitespace-only title → verify rejection
- [ ] T064 [P] Add docstrings to all functions in `src/models.py`
- [ ] T065 [P] Add docstrings to all methods in `src/storage.py`
- [ ] T066 [P] Add docstrings to all functions in `src/operations.py`
- [ ] T067 [P] Add docstrings to all functions in `src/main.py`
- [ ] T068 Update `README.md` with detailed usage examples and screenshots of menu
- [ ] T069 Update `README.md` with setup instructions: `uv run src/main.py`
- [ ] T070 Verify all FR-001 through FR-018 requirements met
- [ ] T071 Verify all SC-001 through SC-008 success criteria met
- [ ] T072 Final end-to-end test: Create, list, update, toggle, delete, exit workflow

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Depends on Foundational - No dependencies on other stories ✅ True MVP
- **User Story 2 (P2)**: Depends on Foundational - Independent of US1 but enhances it
- **User Story 3 (P3)**: Depends on Foundational - Independent of US1/US2 but complements them
- **User Story 4 (P4)**: Depends on Foundational - Independent of US1/US2/US3
- **User Story 5 (P5)**: Depends on Foundational - Works with any user story combination

### Within Each User Story

- Operations functions before UI handlers
- Helper functions before handler functions that use them
- Main loop integration after individual handlers complete
- Testing after implementation

### Parallel Opportunities

**Phase 1 (Setup)**:
- T002, T003, T004 can all run in parallel after T001

**Phase 2 (Foundational)**:
- T005 and T006 (models) can run together
- T008-T013 (storage methods) can all run in parallel after T007
- T014 (operations singleton) runs after storage complete

**Phase 3 (US1)**:
- T015-T018 (operations functions) can all run in parallel
- T019-T021 (UI helpers) can run in parallel after operations
- T022-T023 (handlers) run after helpers
- T024-T025 (main loop) run after handlers

**Phase 4-7 (US2-US5)**:
- Each user story's [P] tasks can run in parallel within that story
- Different user stories can be worked on in parallel by different developers

**Phase 8 (Polish)**:
- T051-T056 (error handling) can all run in parallel
- T064-T067 (docstrings) can all run in parallel
- T057-T063 (tests) should run sequentially to avoid confusion

---

## Parallel Example: Foundational Phase

```bash
# After T007 completes, launch all storage methods together:
Task: "Implement add() method in TaskStorage (src/storage.py)"
Task: "Implement get() method in TaskStorage (src/storage.py)"
Task: "Implement get_all() method in TaskStorage (src/storage.py)"
Task: "Implement update() method in TaskStorage (src/storage.py)"
Task: "Implement remove() method in TaskStorage (src/storage.py)"
Task: "Implement count() method in TaskStorage (src/storage.py)"
```

---

## Parallel Example: User Story 1

```bash
# After T014 completes, launch operations functions together:
Task: "Implement create_task() in src/operations.py"
Task: "Implement list_tasks() in src/operations.py"
Task: "Implement get_task() in src/operations.py"
Task: "Implement task_count() in src/operations.py"

# Then UI helpers together:
Task: "Create display_menu() in src/main.py"
Task: "Create display_tasks() in src/main.py"
Task: "Create get_string_input() in src/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T004)
2. Complete Phase 2: Foundational (T005-T014) **CRITICAL - blocks all stories**
3. Complete Phase 3: User Story 1 (T015-T026)
4. **STOP and VALIDATE**: Test User Story 1 independently
   - Create tasks, list tasks, exit
   - Verify ID assignment, status defaults, empty list handling
5. MVP ready! Application has basic value

### Incremental Delivery

1. **Foundation** (Phases 1-2) → Core architecture ready
2. **MVP** (Phase 3: US1) → Create and view tasks → **Deploy/Demo**
3. **Enhanced** (Phase 4: US2) → Add toggle complete → **Deploy/Demo**
4. **Flexible** (Phase 5: US3) → Add update capability → **Deploy/Demo**
5. **Complete** (Phase 6: US4) → Add delete capability → **Deploy/Demo**
6. **Polished** (Phase 7: US5) → Add exit handling → **Deploy/Demo**
7. **Production** (Phase 8) → Edge cases, docs, validation → **Final Release**

Each phase adds value without breaking previous functionality.

### Parallel Team Strategy

With 3 developers after Foundational phase completes:

- **Developer A**: User Story 1 (T015-T026) - Create & View
- **Developer B**: User Story 2 (T027-T032) - Toggle Status
- **Developer C**: User Story 3 (T033-T038) - Update Tasks

Then integrate, then move to US4-US5 together.

---

## Task Summary

- **Total Tasks**: 72 implementation + testing tasks
- **Parallel Tasks**: 31 tasks marked [P] can run in parallel
- **User Stories**: 5 stories (US1-US5) mapped to spec.md priorities
- **MVP Scope**: Phases 1-3 (T001-T026) = 26 tasks for basic working app
- **Full Feature**: All phases = 72 tasks for complete Phase 1 application

## Task Distribution by User Story

- **Setup**: 4 tasks (T001-T004)
- **Foundational**: 10 tasks (T005-T014) - **BLOCKS ALL STORIES**
- **US1 (Create/View)**: 12 tasks (T015-T026) - MVP
- **US2 (Toggle Status)**: 6 tasks (T027-T032)
- **US3 (Update)**: 6 tasks (T033-T038)
- **US4 (Delete)**: 6 tasks (T039-T044)
- **US5 (Exit)**: 6 tasks (T045-T050)
- **Polish**: 22 tasks (T051-T072)

## MVP Definition

**Minimum Viable Product** = Phases 1-3 only:
- Setup + Foundational + User Story 1
- Tasks T001-T026 (26 tasks)
- Delivers: Create tasks, list tasks, exit application
- Validates architecture for future expansion
- Can be demonstrated and used immediately

---

## Notes

- All tasks follow `- [ ] [ID] [P?] [Story?] Description with path` format
- [P] = different files, no dependencies, can run in parallel
- [Story] label (US1-US5) maps to spec.md user stories
- Each user story independently completable and testable
- No automated tests - manual testing per Phase 1 spec
- Constitution compliant: Python 3.13+, stdlib only, modular /src structure
- Ready for execution: Each task has specific file path and clear action
