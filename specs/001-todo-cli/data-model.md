# Data Model: TodoCLI Application

## Overview
This document defines the data model for the TodoCLI application, including entities, their attributes, relationships, and validation rules.

## Entities

### Todo
The core entity representing a single task in the todo list.

**Attributes**:
- `id` (integer, required): Sequential 1-based identifier for the todo
  - Must be unique within the system
  - Assigned incrementally when a new todo is created
  - Cannot be modified after creation
- `title` (string, required): The title or name of the task
  - Length: 1-100 characters
  - Cannot be empty or whitespace-only
  - Required for all todos
- `description` (string, optional): Additional details about the task
  - Can be empty or null
  - No length restrictions beyond system limits
- `completed` (boolean, required): Status of the task
  - True: Task is completed (displayed with ✅)
  - False: Task is pending (displayed with ☐)

**Validation Rules**:
1. Title must be between 1 and 100 characters (inclusive)
2. Title cannot be empty or contain only whitespace
3. ID must be a positive integer
4. ID must be unique within the collection
5. Completed status must be a boolean value

**State Transitions**:
- A todo can transition from pending (False) to completed (True) via the complete operation
- A todo can transition from completed (True) back to pending (False) via the complete operation (toggle)

**Relationships**:
- Todos exist within a TodoManager collection
- Each todo has a unique position in the collection based on its ID

## Collections

### TodoManager
A collection class that manages multiple Todo objects.

**Responsibilities**:
- Creating new todos with sequential IDs
- Retrieving todos by ID
- Updating todo properties
- Deleting todos
- Listing all todos
- Managing the collection state in memory

**Operations**:
- `add_todo(title, description)`: Creates a new todo with the next available ID
- `get_todo(todo_id)`: Retrieves a specific todo by ID
- `update_todo(todo_id, title, description)`: Updates properties of an existing todo
- `delete_todo(todo_id)`: Removes a todo from the collection
- `list_todos()`: Returns all todos in the collection
- `complete_todo(todo_id)`: Toggles the completion status of a todo