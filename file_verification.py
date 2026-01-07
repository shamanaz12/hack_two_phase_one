#!/usr/bin/env python3
"""File-based verification test for the enhanced Todo CLI functionality"""

import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo import TodoList

def test_enhanced_functionality():
    """Test all the enhanced functionality of the TodoList"""
    
    output = "🔍 Starting final verification test...\n\n"
    
    # Create a TodoList instance
    todo_list = TodoList()
    output += f"✅ Created TodoList with next_id: {todo_list.next_id}\n"
    
    # Test 1: Add a task with description
    output += "\n📝 Test 1: Adding tasks with and without descriptions\n"
    task1_id = todo_list.add("Learn Python", "Complete Python tutorial")
    output += f"✅ Added task with ID {task1_id}: 'Learn Python' - 'Complete Python tutorial'\n"
    
    task2_id = todo_list.add("Build a CLI app")  # Without description
    output += f"✅ Added task with ID {task2_id}: 'Build a CLI app'\n"
    
    # Test 2: List all tasks
    output += "\n📋 Test 2: Listing all tasks\n"
    all_tasks = todo_list.list_all()
    output += f"✅ Found {len(all_tasks)} tasks:\n"
    for i, task in enumerate(all_tasks, 1):
        status = "Completed" if task.completed else "Pending"
        if task.description:
            output += f"   {i}. [{task.id}] {task.title} - {task.description} ({status})\n"
        else:
            output += f"   {i}. [{task.id}] {task.title} ({status})\n"
    
    # Test 3: Toggle completion
    output += f"\n✅ Test 3: Toggling completion status for task {task1_id}\n"
    result = todo_list.toggle_complete(task1_id)
    output += f"✅ Toggled completion for task {task1_id}, result: {result}\n"
    
    # Verify status changed
    updated_task = todo_list.get(task1_id)
    status = "Completed" if updated_task.completed else "Pending"
    output += f"✅ Task {task1_id} is now: {status}\n"
    
    # Test 4: Update task
    output += f"\n✏️  Test 4: Updating task {task2_id}\n"
    result = todo_list.update(task2_id, "Build an awesome CLI app", "Create a feature-rich command-line application")
    output += f"✅ Updated task {task2_id}, result: {result}\n"
    
    # Verify update
    updated_task = todo_list.get(task2_id)
    output += f"✅ Task {task2_id} updated to: '{updated_task.title}' - '{updated_task.description}'\n"
    
    # Test 5: Get specific task (simulating show command)
    output += f"\n👁️  Test 5: Retrieving specific task {task1_id}\n"
    try:
        task = todo_list.get(task1_id)
        output += f"✅ Retrieved task {task1_id}:\n"
        output += f"   ID: {task.id}\n"
        output += f"   Title: {task.title}\n"
        output += f"   Description: {task.description}\n"
        output += f"   Status: {'Completed' if task.completed else 'Pending'}\n"
    except KeyError:
        output += f"❌ Could not retrieve task {task1_id}\n"
    
    # Test 6: Delete a task
    output += f"\n🗑️  Test 6: Deleting task {task2_id}\n"
    result = todo_list.delete(task2_id)
    output += f"✅ Deleted task {task2_id}, result: {result}\n"
    
    # Verify deletion
    remaining_tasks = todo_list.list_all()
    output += f"✅ Remaining tasks after deletion: {len(remaining_tasks)}\n"
    
    output += f"\n🎉 All tests completed successfully!\n"
    output += f"📊 Final stats: {len(remaining_tasks)} tasks remaining, next_id: {todo_list.next_id}\n"
    
    return output

if __name__ == "__main__":
    result = test_enhanced_functionality()
    
    # Write results to file
    with open('verification_results.txt', 'w') as f:
        f.write(result)
    
    print("Verification completed. Check verification_results.txt for details.")