#!/usr/bin/env python3
"""Test to verify the Todo CLI is working by writing to a file"""

from src.todo import TodoList

# Create a todo list and add an item
todo_list = TodoList()

# Add a todo
todo_id = todo_list.add("Test task", "This is a test task")

# List all todos
todos = todo_list.list_all()

# Write results to a file
with open('test_output.txt', 'w') as f:
    f.write(f"Created TodoList\n")
    f.write(f"Added task with ID: {todo_id}\n")
    f.write(f"Number of todos: {len(todos)}\n")
    
    for i, todo in enumerate(todos, 1):
        status = "Completed" if todo.completed else "Pending"
        f.write(f"Todo {i}: {todo.title} - {status}\n")

print("Test completed. Check test_output.txt for results.")