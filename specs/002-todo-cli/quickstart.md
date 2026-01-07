# Quickstart Guide: Todo CLI Application

## Overview
This guide provides instructions for setting up and using the Todo CLI application.

## Prerequisites
- Python 3.11 or higher
- No additional dependencies required

## Installation
1. Clone or download the repository
2. Navigate to the project directory
3. The application is ready to use - no installation required

## Usage
The application provides the following commands:

### Add a new todo
```bash
python main.py add "Title of the task" "Optional description"
```

### List all todos
```bash
python main.py list
```
Output format: `[ID] Title [Status]`
- Status: ☐ for pending, ✅ for completed

### Update an existing todo
```bash
python main.py update ID "New title" "Optional new description"
```

### Delete a todo
```bash
python main.py delete ID
```

### Mark a todo as complete/incomplete
```bash
python main.py complete ID
```
This toggles the completion status of the todo item.

## Examples
```bash
# Add a new todo
python main.py add "Buy groceries" "Get milk, bread, and eggs"

# List all todos
python main.py list

# Update a todo (ID 1)
python main.py update 1 "Buy groceries and cook dinner" "Get ingredients for tonight's meal"

# Mark a todo as complete (ID 1)
python main.py complete 1

# Delete a todo (ID 2)
python main.py delete 2
```

## Error Handling
- Attempting operations on non-existent IDs will result in an error message
- Titles longer than 100 characters will result in an error message
- Invalid commands will display usage information