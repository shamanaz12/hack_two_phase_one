#!/usr/bin/env python3
"""
Test script to verify TodoCLI functionality works as expected.
"""
import sys
import os

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.todo import TodoManager
from src.cli import create_parser, route_command


def test_functionality():
    """Test the complete functionality in one TodoManager instance."""
    print("Testing TodoCLI functionality...")

    # Create a TodoManager instance
    manager = TodoManager()

    # Test 1: Add a todo
    print("\n1. Adding a todo...")
    args_add = create_parser().parse_args(['add', 'Buy milk', 'Get groceries from store'])
    route_command(manager, args_add)
    print("OK Todo added")

    # Test 2: List todos
    print("\n2. Listing todos...")
    args_list = create_parser().parse_args(['list'])
    route_command(manager, args_list)
    print("OK Todos listed")

    # Test 3: Update the todo
    print("\n3. Updating the todo...")
    args_update = create_parser().parse_args(['update', '1', 'Buy milk and bread', 'Updated description'])
    route_command(manager, args_update)
    print("OK Todo updated")

    # Test 4: Complete the todo
    print("\n4. Completing the todo...")
    args_complete = create_parser().parse_args(['complete', '1'])
    route_command(manager, args_complete)
    print("OK Todo completed")

    # Test 5: List todos again to see the completed status
    print("\n5. Listing todos again to see completion status...")
    route_command(manager, args_list)
    print("OK Todos listed")

    # Test 6: Add another todo
    print("\n6. Adding another todo...")
    args_add2 = create_parser().parse_args(['add', 'Call mom'])
    route_command(manager, args_add2)
    print("OK Second todo added")

    # Test 7: List all todos
    print("\n7. Listing all todos...")
    route_command(manager, args_list)

    # Test 8: Delete the first todo
    print("\n8. Deleting the first todo (ID 1)...")
    args_delete = create_parser().parse_args(['delete', '1'])
    route_command(manager, args_delete)
    print("OK First todo deleted")

    # Test 9: List todos to confirm deletion
    print("\n9. Listing todos to confirm deletion...")
    route_command(manager, args_list)

    print("\nOK All tests completed successfully!")


if __name__ == "__main__":
    test_functionality()