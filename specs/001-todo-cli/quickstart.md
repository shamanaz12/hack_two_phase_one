# Quickstart Guide: TodoCLI Application

## Overview
This guide provides a quick introduction to setting up and using the TodoCLI application. The application is a command-line interface for managing todos with in-memory storage.

## Prerequisites
- Python 3.11 or higher
- No additional dependencies required (pure Python standard library)

## Installation
The TodoCLI application is a pure Python application with no external dependencies. Simply clone or download the repository and ensure you have Python 3.11+ installed.

```bash
# Clone the repository
git clone <repository-url>
cd <repository-directory>

# Verify Python version
python --version  # Should be Python 3.11+
```

## Usage Examples

### Adding a Todo
Add a new todo with a title and optional description:

```bash
python main.py add "Buy milk" "Get groceries from store"
```

### Listing Todos
View all todos in your list:

```bash
python main.py list
```

Expected output:
```
[1] Buy milk ☐
[2] Call mom ☐
```

### Updating a Todo
Update an existing todo by ID with a new title and optional description:

```bash
python main.py update 1 "Buy milk and bread" "Get groceries from store and bakery"
```

### Deleting a Todo
Remove a todo by ID:

```bash
python main.py delete 2
```

### Completing a Todo
Toggle the completion status of a todo by ID:

```bash
python main.py complete 1
```

After completion, the list command will show:
```
[1] Buy milk ✅
```

## Command Reference

### Add Command
```bash
python main.py add "<title>" "[description]"
```
- Title is required and must be 1-100 characters
- Description is optional

### List Command
```bash
python main.py list
```
- Displays all todos with ID, title, and status icon

### Update Command
```bash
python main.py update <id> "<title>" "[description]"
```
- ID must be an existing todo ID
- Title is required and must be 1-100 characters
- Description is optional

### Delete Command
```bash
python main.py delete <id>
```
- ID must be an existing todo ID

### Complete Command
```bash
python main.py complete <id>
```
- ID must be an existing todo ID
- Toggles the completion status (pending ↔ completed)

## Error Handling
The application provides clear error messages when invalid operations are attempted:
- Attempting to update/delete/complete a non-existent ID
- Providing a title that exceeds 100 characters
- Other validation failures