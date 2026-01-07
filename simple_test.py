#!/usr/bin/env python3
"""Simple test to verify the Todo CLI is working"""

from src.todo import TodoList

# Create a todo list and add an item
todo_list = TodoList()
print("Created TodoList")

# Add a todo
todo_id = todo_list.add("Test task", "This is a test task")
print(f"Added task with ID: {todo_id}")

# List all todos
todos = todo_list.list_all()
print(f"Number of todos: {len(todos)}")

for i, todo in enumerate(todos, 1):
    status = "Completed" if todo.completed else "Pending"
    print(f"Todo {i}: {todo.title} - {status}")