# Todo App Constitution

## Core Principles

### I. Python-First, Standard Library Focus
- **Language**: Python 3.13+ exclusively
- **Dependencies**: Minimize external packages; prefer standard library
- **Package Management**: UV for project setup and dependency management
- **Rationale**: Simplicity, maintainability, and learning focus; reduce complexity and external dependency risks

### II. Modular Architecture
- **Structure**: All source code under `/src` directory
  - `src/main.py` - Entry point and CLI loop
  - `src/models.py` - Data models (Task class)
  - `src/storage.py` - In-memory storage management
  - `src/operations.py` - CRUD operations
  - `src/cli.py` (optional) - CLI helpers if needed
- **Separation of Concerns**: Clear boundaries between data models, storage, operations, and interface
- **Testability**: Design all modules to be independently testable
- **Rationale**: Clean architecture enables future evolution (persistence, APIs, AI features)

### III. In-Memory Storage (Phase 1 Constraint)
- **Storage Type**: In-memory only using Python lists/dicts or custom Task objects
- **ID Strategy**: Auto-incrementing integers starting from 1
- **Persistence**: None - all data lost on application exit
- **Data Model**: Task fields:
  - `id` (int, auto-assigned, immutable)
  - `title` (str, required)
  - `description` (str, optional)
  - `status` (str, default="incomplete", values: "incomplete"|"complete")
- **Rationale**: Simplifies Phase 1 implementation; establishes patterns for future persistence layers

### IV. Console Interface Only
- **Interface Type**: Interactive console using `input()` and `print()`
- **CLI Libraries**: Prefer stdlib; consider `argparse` if needed, but pure Python preferred for Phase 1
- **User Experience**: Clear prompts, readable output, graceful error messages
- **Commands**: Support 5 core operations:
  1. Create task (title + optional description)
  2. List all tasks (with IDs and status)
  3. Update task (modify title/description/status)
  4. Delete task (by ID)
  5. Exit application
- **Rationale**: Minimal viable interface; console-first approach validates core logic before adding complexity

### V. Code Quality Standards
- **Readability**: Clear variable names, logical structure, PEP 8 compliance
- **Documentation**:
  - Inline comments for complex logic
  - Docstrings for functions and classes
  - Comprehensive README.md with setup, usage, and examples
  - CLAUDE.md maintained with project rules and standards
- **Error Handling**: Graceful handling of invalid inputs, missing tasks, edge cases
- **Validation**: Input validation at boundaries (user input)
- **Rationale**: Maintainable, professional code that serves as learning foundation

### VI. Testing Mindset (Phase 1: Design Focus)
- **Testability**: Design all code to be unit-testable
- **Future-Ready**: Structure code anticipating unit tests in future phases
- **Manual Verification**: Thorough manual testing of all features in Phase 1
- **Test Scenarios**: Document test cases in specs/tasks
- **Rationale**: Phase 1 focuses on implementation; testing infrastructure comes in Phase 2

### VII. Simplicity and YAGNI
- **Start Simple**: Implement only required features for Phase 1
- **No Over-Engineering**: Avoid premature abstractions, unused features, or speculative generality
- **Minimal Viable Product**: Fully working core functionality before enhancements
- **Rationale**: Learn fundamentals first; complexity grows with requirements

## Technical Standards

### Python Style
- Follow PEP 8 style guide
- Maximum line length: 88 characters (Black formatter default)
- Type hints encouraged but not mandatory for Phase 1
- Clear function and variable names over clever code

### Project Structure
```
todo_app/
├── src/
│   ├── __init__.py
│   ├── main.py          # Entry point, CLI loop
│   ├── models.py        # Task class/data structures
│   ├── storage.py       # In-memory storage
│   └── operations.py    # CRUD operations
├── specs/
│   └── phase-1/
│       ├── spec.md
│       ├── plan.md
│       └── tasks.md
├── history/
│   ├── prompts/
│   │   ├── constitution/
│   │   ├── general/
│   │   └── <feature-name>/
│   └── adr/
├── .specify/
│   ├── memory/
│   │   └── constitution.md
│   └── templates/
├── README.md
├── CLAUDE.md
└── pyproject.toml       # UV project config
```

### Error Handling
- Validate user input at entry points
- Provide clear error messages (not just stack traces)
- Handle edge cases: empty lists, invalid IDs, invalid status values
- Never crash on user input - recover gracefully

### Security (Phase 1 Scope)
- Input validation: prevent injection or malformed data
- No external API calls or network operations
- No file system operations (except reading own code)
- No sensitive data handling required

## Development Workflow

### Feature Development Process
1. **Spec**: Define requirements in `specs/<feature>/spec.md`
2. **Plan**: Create architectural plan in `specs/<feature>/plan.md`
3. **Tasks**: Break down into testable tasks in `specs/<feature>/tasks.md`
4. **Implement**: Write code following standards
5. **Verify**: Manual testing of all paths
6. **Document**: Update README, record PHR

### Change Management
- **Small Changes**: Prefer small, incremental commits
- **Code References**: Use `file:line` format when discussing code
- **Traceability**: All changes traceable to specs
- **No Unrelated Edits**: Change only what's needed for the feature

### Documentation Requirements
- **README.md**: Setup, installation (UV), usage examples, feature list
- **CLAUDE.md**: Project rules for AI assistant
- **PHRs**: Record all significant development sessions in `history/prompts/`
- **ADRs**: Document architectural decisions in `history/adr/` when significant

## Phase 1 Success Criteria

### Functional Requirements
- ✅ Fully working interactive console application
- ✅ All 5 core operations functional (Create, List, Update, Delete, Exit)
- ✅ Data persists for session duration (lost on exit)
- ✅ Clear user interface with prompts and feedback

### Quality Requirements
- ✅ Clean, modular code structure under `/src`
- ✅ No bugs in core workflows (verified manually)
- ✅ Graceful error handling for invalid inputs
- ✅ Comprehensive README with usage instructions

### Process Requirements
- ✅ All changes traceable to specs in `specs/phase-1/`
- ✅ PHRs created for development sessions
- ✅ Easy to run: `uv run src/main.py` or equivalent
- ✅ Foundation ready for Phase 2 evolution

### Non-Goals (Out of Scope for Phase 1)
- ❌ File/database persistence
- ❌ Web interface or API
- ❌ Multi-user support
- ❌ Authentication/authorization
- ❌ AI features
- ❌ Automated testing (designed for, not implemented)
- ❌ Task priorities, due dates, categories (future enhancements)

## Governance

### Constitution Authority
- This constitution supersedes other documentation for architecture and quality decisions
- Changes to constitution require:
  1. Documentation of rationale (ADR)
  2. Update to version and last amended date
  3. PHR recording the change

### Compliance
- All code must verify compliance with principles
- Complexity must be justified against YAGNI principle
- Use CLAUDE.md for operational guidance during development

### Amendments
- Major changes increment version (e.g., 1.0 → 2.0)
- Minor changes increment patch (e.g., 1.0 → 1.1)
- All amendments recorded in ADRs

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30
