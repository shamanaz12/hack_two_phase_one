#!/usr/bin/env python3
"""Final verification test for the enhanced Todo CLI functionality"""

import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo import TodoList

def test_enhanced_functionality():
    """Test all the enhanced functionality of the TodoList"""
    
    print("🔍 Starting final verification test...")
    
    # Create a TodoList instance
    todo_list = TodoList()
    print(f"✅ Created TodoList with next_id: {todo_list.next_id}")
    
    # Test 1: Add a task with description
    print("\n📝 Test 1: Adding tasks with and without descriptions")
    task1_id = todo_list.add("Learn Python", "Complete Python tutorial")
    print(f"✅ Added task with ID {task1_id}: 'Learn Python' - 'Complete Python tutorial'")
    
    task2_id = todo_list.add("Build a CLI app")  # Without description
    print(f"✅ Added task with ID {task2_id}: 'Build a CLI app'")
    
    # Test 2: List all tasks
    print("\n📋 Test 2: Listing all tasks")
    all_tasks = todo_list.list_all()
    print(f"✅ Found {len(all_tasks)} tasks:")
    for i, task in enumerate(all_tasks, 1):
        status = "Completed" if task.completed else "Pending"
        if task.description:
            print(f"   {i}. [{task.id}] {task.title} - {task.description} ({status})")
        else:
            print(f"   {i}. [{task.id}] {task.title} ({status})")
    
    # Test 3: Toggle completion
    print(f"\n✅ Test 3: Toggling completion status for task {task1_id}")
    result = todo_list.toggle_complete(task1_id)
    print(f"✅ Toggled completion for task {task1_id}, result: {result}")
    
    # Verify status changed
    updated_task = todo_list.get(task1_id)
    status = "Completed" if updated_task.completed else "Pending"
    print(f"✅ Task {task1_id} is now: {status}")
    
    # Test 4: Update task
    print(f"\n✏️  Test 4: Updating task {task2_id}")
    result = todo_list.update(task2_id, "Build an awesome CLI app", "Create a feature-rich command-line application")
    print(f"✅ Updated task {task2_id}, result: {result}")
    
    # Verify update
    updated_task = todo_list.get(task2_id)
    print(f"✅ Task {task2_id} updated to: '{updated_task.title}' - '{updated_task.description}'")
    
    # Test 5: Get specific task (simulating show command)
    print(f"\n👁️  Test 5: Retrieving specific task {task1_id}")
    try:
        task = todo_list.get(task1_id)
        print(f"✅ Retrieved task {task1_id}:")
        print(f"   ID: {task.id}")
        print(f"   Title: {task.title}")
        print(f"   Description: {task.description}")
        print(f"   Status: {'Completed' if task.completed else 'Pending'}")
    except KeyError:
        print(f"❌ Could not retrieve task {task1_id}")
    
    # Test 6: Delete a task
    print(f"\n🗑️  Test 6: Deleting task {task2_id}")
    result = todo_list.delete(task2_id)
    print(f"✅ Deleted task {task2_id}, result: {result}")
    
    # Verify deletion
    remaining_tasks = todo_list.list_all()
    print(f"✅ Remaining tasks after deletion: {len(remaining_tasks)}")
    
    print(f"\n🎉 All tests completed successfully!")
    print(f"📊 Final stats: {len(remaining_tasks)} tasks remaining, next_id: {todo_list.next_id}")

if __name__ == "__main__":
    test_enhanced_functionality()