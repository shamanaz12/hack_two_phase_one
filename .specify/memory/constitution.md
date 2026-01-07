<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Modified principles: Added Python-specific principles
- Added sections: Technology Stack, Development Workflow
- Removed sections: None
- Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated
  - .specify/templates/tasks-template.md ✅ updated
- Follow-up TODOs: None
-->

# TodoCLI Constitution

## Core Principles

### I. Python-First (MANDATORY)
All development MUST target Python 3.11+ exclusively; Code must be compatible with Python 3.11 and above; Clear justification required for any version-specific features beyond 3.11.

### II. Minimal Dependencies (NON-NEGOTIABLE)
ZERO runtime dependencies except pytest for testing; All functionality must be built-in or use Python standard library; Third-party dependencies are prohibited in runtime code.

### III. Test-Driven Development (NON-NEGOTIABLE)
100% TDD mandatory: Tests written → Requirements confirmed → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced; All features must have corresponding tests before implementation.

### IV. In-Memory Operations
All operations MUST be in-memory only; No file system persistence during runtime; Data manipulation happens only in memory with optional export functionality.

### V. Structured Project Architecture
Mandatory file structure: src/todo.py (business logic), src/cli.py (command-line interface), src/main.py (application entry point); Each module has a single, clear responsibility; Clear separation between business logic and interface.

### VI. Visual Status Indication
Task display MUST use ID 1-based numbering; Status icons required: ✅ for completed, ☐ for pending; Visual clarity is essential for user experience.

## Technology Stack
- Python 3.11+ (required)
- pytest for testing (only allowed external dependency)
- Standard library for all functionality
- Command-line interface (CLI) as primary interaction method

## Development Workflow
- All features must follow TDD approach
- Code review must verify compliance with constitution
- Tests must achieve 100% coverage before merge
- New code must fit into the required three-file structure
- Status icons (✅☐) must be implemented for all task displays

## Governance
This constitution supersedes all other development practices; Amendments require documentation and team approval; All PRs/reviews must verify compliance with these principles; Breaking changes to the core architecture require explicit approval.

**Version**: 1.1.0 | **Ratified**: 2025-01-07 | **Last Amended**: 2026-01-07
