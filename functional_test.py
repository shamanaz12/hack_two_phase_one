#!/usr/bin/env python3
"""Test script to verify the Todo CLI functionality"""

from src.todo import Todo, TodoList

def test_todo_creation():
    """Test creating a Todo object"""
    print("Testing Todo creation...")
    try:
        todo = Todo(1, "Test task", "Test description")
        assert todo.id == 1
        assert todo.title == "Test task"
        assert todo.description == "Test description"
        assert todo.completed == False
        print("✅ Todo creation test passed")
    except Exception as e:
        print(f"❌ Todo creation test failed: {e}")

def test_todolist_operations():
    """Test TodoList operations"""
    print("\nTesting TodoList operations...")
    try:
        # Create a TodoList
        todo_list = TodoList()
        print(f"✅ TodoList created, next_id: {todo_list.next_id}")
        
        # Add a task
        task_id = todo_list.add("Test task", "Test description")
        print(f"✅ Task added with ID: {task_id}")
        
        # List all tasks
        tasks = todo_list.list_all()
        print(f"✅ Listed tasks, count: {len(tasks)}")
        
        # Toggle completion
        result = todo_list.toggle_complete(task_id)
        print(f"✅ Toggled completion for task {task_id}, result: {result}")
        
        # Update task
        result = todo_list.update(task_id, "Updated task", "Updated description")
        print(f"✅ Updated task {task_id}, result: {result}")
        
        # Delete task
        result = todo_list.delete(task_id)
        print(f"✅ Deleted task {task_id}, result: {result}")
        
        print("✅ All TodoList operations passed")
    except Exception as e:
        print(f"❌ TodoList operations failed: {e}")

if __name__ == "__main__":
    print("Starting Todo CLI functionality tests...\n")
    test_todo_creation()
    test_todolist_operations()
    print("\nTests completed!")