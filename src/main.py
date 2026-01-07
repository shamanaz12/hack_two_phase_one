"""
Main entry point for the Todo CLI application - FIXED VERSION
"""
import sys
import os
# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from todo import TodoList
from cli import run_cli

def main():
    """Application entry point - WITH CONFIRMATION"""
    todo_list = TodoList()
    run_cli(todo_list)

if __name__ == "__main__":
    main()
