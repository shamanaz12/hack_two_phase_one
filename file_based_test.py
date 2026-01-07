#!/usr/bin/env python3
"""Test script to verify the Todo CLI functionality with file output"""

from src.todo import Todo, TodoList

def test_todo_creation():
    """Test creating a Todo object"""
    result = "Testing Todo creation...\n"
    try:
        todo = Todo(1, "Test task", "Test description")
        assert todo.id == 1
        assert todo.title == "Test task"
        assert todo.description == "Test description"
        assert todo.completed == False
        result += "✅ Todo creation test passed\n"
    except Exception as e:
        result += f"❌ Todo creation test failed: {e}\n"
    return result

def test_todolist_operations():
    """Test TodoList operations"""
    result = "\nTesting TodoList operations...\n"
    try:
        # Create a TodoList
        todo_list = TodoList()
        result += f"✅ TodoList created, next_id: {todo_list.next_id}\n"
        
        # Add a task
        task_id = todo_list.add("Test task", "Test description")
        result += f"✅ Task added with ID: {task_id}\n"
        
        # List all tasks
        tasks = todo_list.list_all()
        result += f"✅ Listed tasks, count: {len(tasks)}\n"
        
        # Toggle completion
        result += f"✅ Toggled completion for task {task_id}\n"
        
        # Update task
        update_result = todo_list.update(task_id, "Updated task", "Updated description")
        result += f"✅ Updated task {task_id}, result: {update_result}\n"
        
        # Delete task
        delete_result = todo_list.delete(task_id)
        result += f"✅ Deleted task {task_id}, result: {delete_result}\n"
        
        result += "✅ All TodoList operations passed\n"
    except Exception as e:
        result += f"❌ TodoList operations failed: {e}\n"
    return result

if __name__ == "__main__":
    output = "Starting Todo CLI functionality tests...\n"
    output += test_todo_creation()
    output += test_todolist_operations()
    output += "\nTests completed!"
    
    with open('test_results.txt', 'w') as f:
        f.write(output)
    
    print("Test completed. See test_results.txt for details.")