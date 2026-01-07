# TodoCLI Application

A command-line interface for managing todos with in-memory storage.

## Overview

TodoCLI is a simple command-line application that allows you to manage your todos directly from the terminal. It supports adding, listing, updating, deleting, and completing todos with in-memory storage.

## Prerequisites

- Python 3.11 or higher

## Installation

The TodoCLI application is a pure Python application with no external dependencies. Simply clone or download the repository and ensure you have Python 3.11+ installed.

```bash
# Clone the repository
git clone <repository-url>
cd <repository-directory>

# Verify Python version
python --version  # Should be Python 3.11+
```

## Usage

### Adding a Todo
Add a new todo with a title and optional description:

```bash
python src/main.py add "Buy milk" --description "Get groceries from store"
```

### Listing Todos
View all todos in your list:

```bash
python src/main.py list
```

Expected output:
```
[1] Buy milk - Get groceries from store ☐
[2] Call mom ☐
```

### Showing a Specific Todo
View details of a specific todo:

```bash
python src/main.py show 1
```

Expected output:
```
ID: 1
Title: Buy milk
Description: Get groceries from store
Status: Pending
```

### Updating a Todo
Update an existing todo by ID with a new title and/or description:

```bash
python src/main.py update 1 --title "Buy milk and bread" --description "Get groceries from store and bakery"
```

### Deleting a Todo
Remove a todo by ID:

```bash
python src/main.py delete 2
```

### Completing a Todo
Toggle the completion status of a todo by ID:

```bash
python src/main.py complete 1
```

After completion, the list command will show:
```
[1] Buy milk - Get groceries from store ✅
```

## Command Reference

### Add Command
```bash
python src/main.py add "<title>" --description "[description]"
```
- Title is required and must be 1-100 characters
- Description is optional

### List Command
```bash
python src/main.py list
```
- Displays all todos with ID, title, description (if available), and status icon

### Show Command
```bash
python src/main.py show <id>
```
- ID must be an existing todo ID
- Displays detailed information about the specified todo

### Update Command
```bash
python src/main.py update <id> --title "[new title]" --description "[new description]"
```
- ID must be an existing todo ID
- Title and description are optional (only update what you specify)

### Delete Command
```bash
python src/main.py delete <id>
```
- ID must be an existing todo ID

### Complete Command
```bash
python src/main.py complete <id>
```
- ID must be an existing todo ID
- Toggles the completion status (pending ↔ completed)

## Error Handling
The application provides clear error messages when invalid operations are attempted:
- Attempting to update/delete/complete/show a non-existent ID
- Providing a title that exceeds 100 characters
- Other validation failures