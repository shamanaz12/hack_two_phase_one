# Research Document: TodoCLI Application

## Overview
This document captures research findings and decisions made during the planning phase of the TodoCLI application. It addresses all unknowns identified in the technical context and provides rationale for technology choices and implementation approaches.

## Decision: CLI Framework Choice
**Rationale**: Using Python's built-in `argparse` module for command-line argument parsing as it's part of the standard library and requires no additional dependencies, aligning with the constitution's zero runtime dependencies requirement.

**Alternatives considered**: 
- `click` library: More feature-rich but would introduce a dependency
- `sys.argv` direct parsing: More manual work, less robust

## Decision: Data Storage Approach
**Rationale**: Implementing in-memory storage using Python lists and objects as required by the constitution. This approach provides simplicity and meets the requirement of no file system persistence during runtime.

**Alternatives considered**:
- JSON file storage: Would violate in-memory only requirement
- SQLite in-memory: Would still require file operations
- Dictionary-based storage: Used as the implementation approach for the TodoManager

## Decision: Todo ID Management
**Rationale**: Implementing sequential 1-based ID numbering as required by the constitution. IDs will be assigned incrementally starting from 1, and deleted IDs will not be reused to maintain consistency.

**Alternatives considered**:
- 0-based indexing: Would violate constitution requirement
- Random ID generation: Would be less intuitive for users
- UUIDs: Would be unnecessarily complex for CLI application

## Decision: Status Representation
**Rationale**: Using boolean values internally to represent completion status (True for completed, False for pending) and displaying with the required icons (✅ for completed, ☐ for pending) as specified in the constitution.

**Alternatives considered**:
- String representation ("completed", "pending"): More verbose
- Integer representation (1/0): Less clear than boolean

## Decision: Input Validation
**Rationale**: Implementing validation for title length (1-100 characters) as specified in the requirements. This ensures data quality and prevents overly long titles from affecting display.

**Alternatives considered**:
- No validation: Would allow poor data quality
- Different character limits: 1-100 is reasonable for CLI display

## Decision: Error Handling Strategy
**Rationale**: Implementing clear error messages when invalid operations are attempted (e.g., updating/deleting non-existent todos). This provides good user experience while keeping the implementation simple.

**Alternatives considered**:
- Silent failures: Would be confusing to users
- Generic error messages: Would be less helpful

## Decision: Testing Framework
**Rationale**: Using pytest as required by the constitution (the only allowed external dependency for testing). This provides a robust testing framework with good assertion capabilities and test organization.

**Alternatives considered**:
- unittest: Built-in but more verbose
- nosetests: Not actively maintained