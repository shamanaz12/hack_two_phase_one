# API Contract: TodoCLI Application

## Overview
This document defines the API contract for the TodoCLI application command-line interface. It specifies the available commands, their parameters, expected inputs, and outputs.

## Command Structure
```
python main.py <command> [arguments]
```

## Commands

### 1. Add Todo
**Command**: `add`
**Description**: Adds a new todo to the list
**Usage**: `python main.py add "<title>" "[description]"`
**Parameters**:
- `title` (string, required): The title of the todo (1-100 characters)
- `description` (string, optional): Additional details about the todo

**Success Response**:
- Todo is added to the in-memory list
- New todo gets the next sequential ID
- No output on success

**Error Responses**:
- Title exceeds 100 characters: "Error: Title must be between 1 and 100 characters"
- Title is empty: "Error: Title cannot be empty"
- Other validation failures: Appropriate error message

### 2. List Todos
**Command**: `list`
**Description**: Displays all todos in the list
**Usage**: `python main.py list`
**Parameters**: None

**Success Response**:
- Format: `[ID] Title StatusIcon`
- Example: 
  ```
  [1] Buy milk ☐
  [2] Call mom ✅
  ```

**Error Responses**: None (empty list shows nothing)

### 3. Update Todo
**Command**: `update`
**Description**: Updates an existing todo's title and/or description
**Usage**: `python main.py update <id> "<title>" "[description]"`
**Parameters**:
- `id` (integer, required): The ID of the todo to update
- `title` (string, required): The new title of the todo (1-100 characters)
- `description` (string, optional): The new description of the todo

**Success Response**:
- Todo is updated in the in-memory list
- No output on success

**Error Responses**:
- Todo with ID does not exist: "Error: Todo with ID <id> does not exist"
- Title exceeds 100 characters: "Error: Title must be between 1 and 100 characters"
- Title is empty: "Error: Title cannot be empty"

### 4. Delete Todo
**Command**: `delete`
**Description**: Removes a todo from the list
**Usage**: `python main.py delete <id>`
**Parameters**:
- `id` (integer, required): The ID of the todo to delete

**Success Response**:
- Todo is removed from the in-memory list
- No output on success

**Error Responses**:
- Todo with ID does not exist: "Error: Todo with ID <id> does not exist"

### 5. Complete Todo
**Command**: `complete`
**Description**: Toggles the completion status of a todo
**Usage**: `python main.py complete <id>`
**Parameters**:
- `id` (integer, required): The ID of the todo to toggle

**Success Response**:
- Todo's completion status is toggled in the in-memory list
- No output on success

**Error Responses**:
- Todo with ID does not exist: "Error: Todo with ID <id> does not exist"

## Data Models

### Todo
```
{
  "id": integer,        // Sequential 1-based identifier
  "title": string,      // Title (1-100 characters)
  "description": string, // Optional description
  "completed": boolean  // Completion status (true/false)
}
```

## Status Indicators
- Pending: ☐
- Completed: ✅

## Validation Rules
1. Title length: 1-100 characters
2. ID must exist in the current list
3. ID must be a positive integer