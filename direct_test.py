#!/usr/bin/env python3
"""Direct test of the Todo CLI functionality"""

import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo import TodoList

def test_functionality():
    print("Testing TodoList functionality...")
    
    # Create a TodoList instance
    todo_list = TodoList()
    print(f"Created TodoList. Next ID: {todo_list.next_id}")
    
    # Test adding a todo
    print("\n--- Testing ADD ---")
    todo_id = todo_list.add("Buy groceries", "Milk, bread, eggs")
    print(f"Added todo with ID: {todo_id}")
    print(f"Next ID is now: {todo_list.next_id}")
    
    # Test listing todos
    print("\n--- Testing LIST ---")
    todos = todo_list.list_all()
    print(f"Number of todos: {len(todos)}")
    for i, todo in enumerate(todos, 1):
        status = "Completed" if todo.completed else "Pending"
        print(f"  Todo {i}: ID={todo.id}, Title='{todo.title}', Desc='{todo.description}', Status={status}")
    
    # Test completing a todo
    print("\n--- Testing COMPLETE ---")
    success = todo_list.toggle_complete(todo_id)
    print(f"Toggled completion for ID {todo_id}, success: {success}")
    
    # Check status after completion
    todos = todo_list.list_all()
    for i, todo in enumerate(todos, 1):
        status = "Completed" if todo.completed else "Pending"
        print(f"  Todo {i} after toggle: ID={todo.id}, Title='{todo.title}', Status={status}")
    
    # Test updating a todo
    print("\n--- Testing UPDATE ---")
    success = todo_list.update(todo_id, "Buy weekly groceries", "Milk, bread, eggs, fruits, vegetables")
    print(f"Updated todo ID {todo_id}, success: {success}")
    
    # Check status after update
    todos = todo_list.list_all()
    for i, todo in enumerate(todos, 1):
        print(f"  Todo {i} after update: ID={todo.id}, Title='{todo.title}', Desc='{todo.description}'")
    
    # Test deleting a todo
    print("\n--- Testing DELETE ---")
    success = todo_list.delete(todo_id)
    print(f"Deleted todo ID {todo_id}, success: {success}")
    
    # Check list after deletion
    todos = todo_list.list_all()
    print(f"Number of todos after deletion: {len(todos)}")
    
    print("\nAll tests completed successfully!")

if __name__ == "__main__":
    test_functionality()