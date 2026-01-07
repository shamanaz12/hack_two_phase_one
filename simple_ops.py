from src.todo import TodoList

# Create a TodoList instance
todo_list = TodoList()

# Add a task
task_id = todo_list.add("Test task")

# Toggle completion
todo_list.toggle_complete(task_id)

# Update the task
todo_list.update(task_id, "Updated test task")

# List all tasks
tasks = todo_list.list_all()

# Delete the task
todo_list.delete(task_id)

# Write a success indicator to a file
with open("success.txt", "w") as f:
    f.write("All TodoList operations completed successfully!")