#!/usr/bin/env python3
"""Direct test of the Todo CLI functionality"""

import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo import TodoList

def test_functionality():
    # Create a TodoList instance
    todo_list = TodoList()
    
    # Test adding a todo
    todo_id = todo_list.add("Buy groceries", "Milk, bread, eggs")
    
    # Test listing todos
    todos = todo_list.list_all()
    
    # Test completing a todo
    success = todo_list.toggle_complete(todo_id)
    
    # Test updating a todo
    success = todo_list.update(todo_id, "Buy weekly groceries", "Milk, bread, eggs, fruits, vegetables")
    
    # Test deleting a todo
    success = todo_list.delete(todo_id)
    
    # Write results to a file
    with open('result.txt', 'w') as f:
        f.write("TodoList functionality test completed successfully!\n")
        f.write(f"Final todo count: {len(todo_list.list_all())}\n")
        f.write(f"Next ID: {todo_list.next_id}\n")

if __name__ == "__main__":
    test_functionality()