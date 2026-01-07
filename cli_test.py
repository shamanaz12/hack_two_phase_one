import sys
from src.todo import TodoList
from src.cli import run_cli

# Simulate command line arguments
sys.argv = ['main.py', 'add', 'My test task']

# Create todo list and run CLI
todo_list = TodoList()
print("About to run CLI with args:", sys.argv[1:])

try:
    run_cli(todo_list)
    print("CLI executed successfully")
except SystemExit:
    print("CLI caused SystemExit (normal for argparse with --help or errors)")
except Exception as e:
    print(f"Error running CLI: {e}")

# Check if the task was added
todos = todo_list.list_all()
print(f"Number of todos after CLI execution: {len(todos)}")
for i, todo in enumerate(todos, 1):
    print(f"Todo {i}: {todo.title} - Completed: {todo.completed}")