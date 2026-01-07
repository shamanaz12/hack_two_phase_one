# Data Model: Todo CLI Application

## Overview
This document defines the data structures and models for the Todo CLI application based on the feature specification.

## Key Entities

### Todo
Represents a single task in the todo list.

**Fields**:
- `id` (int): Unique identifier for the todo item, starting from 1 (1-based indexing)
- `title` (str): Title of the todo item, 1-100 characters
- `description` (str, optional): Optional description of the todo item
- `completed` (bool): Status indicating if the todo item is completed (True) or pending (False)

**Validation Rules**:
- `id` must be a positive integer
- `title` must be between 1-100 characters
- `title` must not be empty or contain only whitespace
- `completed` must be a boolean value

**State Transitions**:
- `pending` (False) → `completed` (True) when the complete command is used
- `completed` (True) → `pending` (False) when the complete command is used on an already completed item (toggle)

### TodoList
Represents a collection of Todo items with methods for CRUD operations.

**Fields**:
- `todos` (list[Todo]): List of Todo objects
- `next_id` (int): Counter for the next available ID (starts at 1)

**Methods**:
- `add(title: str, description: str = None) -> int`: Adds a new todo item and returns its ID
- `get(id: int) -> Todo`: Retrieves a todo item by its ID
- `list_all() -> list[Todo]`: Returns all todo items
- `update(id: int, title: str = None, description: str = None) -> bool`: Updates a todo item, returns True if successful
- `delete(id: int) -> bool`: Deletes a todo item, returns True if successful
- `toggle_complete(id: int) -> bool`: Toggles the completion status of a todo item, returns True if successful

**Validation Rules**:
- IDs must be unique within the list
- Operations on non-existent IDs should return appropriate error indicators
- Title length validation must be enforced during add/update operations

## Relationships
- TodoList contains multiple Todo items
- Each Todo item belongs to exactly one TodoList