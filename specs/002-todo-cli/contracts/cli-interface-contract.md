# CLI Interface Contract: Todo CLI Application

## Overview
This document specifies the command-line interface contract for the Todo CLI application.

## Command Structure
The application follows the structure:
```
python main.py <command> [arguments]
```

## Commands

### ADD Command
**Syntax**: `python main.py add "title" ["description"]`

**Parameters**:
- `title` (required): String representing the todo title (1-100 characters)
- `description` (optional): String representing the todo description

**Response**:
- Success: Todo item added with a unique ID
- Error: Appropriate error message if title exceeds 100 characters

### LIST Command
**Syntax**: `python main.py list`

**Parameters**: None

**Response**:
- Success: Displays all todo items in format `[ID] Title [Status]`
  - Status: ☐ for pending, ✅ for completed
- Error: Message if no items exist

### UPDATE Command
**Syntax**: `python main.py update ID "title" ["description"]`

**Parameters**:
- `ID` (required): Integer representing the todo ID
- `title` (required): String representing the new todo title (1-100 characters)
- `description` (optional): String representing the new todo description

**Response**:
- Success: Todo item updated
- Error: Appropriate error message if ID doesn't exist or title exceeds 100 characters

### DELETE Command
**Syntax**: `python main.py delete ID`

**Parameters**:
- `ID` (required): Integer representing the todo ID

**Response**:
- Success: Todo item deleted
- Error: Appropriate error message if ID doesn't exist

### COMPLETE Command
**Syntax**: `python main.py complete ID`

**Parameters**:
- `ID` (required): Integer representing the todo ID

**Response**:
- Success: Todo item status toggled (pending ↔ completed)
- Error: Appropriate error message if ID doesn't exist

## Error Handling
All commands return appropriate error messages when:
- Invalid arguments are provided
- Non-existent IDs are referenced
- Title length exceeds 100 characters
- Invalid command syntax is used