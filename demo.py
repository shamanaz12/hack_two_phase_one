"""
Demo script to demonstrate the TodoCLI application functionality.
This script shows all required features working in sequence.
"""
from src.todo import TodoManager
from src.cli import create_parser, route_command


def demo():
    print("TodoCLI Application Demo")
    print("=" * 30)
    
    # Create a TodoManager instance to hold todos in memory
    manager = TodoManager()
    
    # 1. ADD: Add new todos
    print("\n1. ADDING TODOS:")
    args_add1 = create_parser().parse_args(['add', 'Buy milk', 'Get groceries from store'])
    route_command(manager, args_add1)
    print("   Added: Buy milk")
    
    args_add2 = create_parser().parse_args(['add', 'Call mom', 'Catch up'])
    route_command(manager, args_add2)
    print("   Added: Call mom")
    
    # 2. LIST: Show all todos
    print("\n2. LISTING TODOS:")
    args_list = create_parser().parse_args(['list'])
    route_command(manager, args_list)
    
    # 3. UPDATE: Update a todo
    print("\n3. UPDATING TODO:")
    args_update = create_parser().parse_args(['update', '1', 'Buy milk and bread'])
    route_command(manager, args_update)
    print("   Updated ID 1: 'Buy milk' -> 'Buy milk and bread'")
    
    # Show updated list
    print("\n   Updated list:")
    route_command(manager, args_list)
    
    # 4. COMPLETE: Toggle completion status
    print("\n4. COMPLETING TODO:")
    args_complete = create_parser().parse_args(['complete', '1'])
    route_command(manager, args_complete)
    print("   Completed ID 1: 'Buy milk and bread'")
    
    # Show list with completed todo
    print("\n   List with completed todo:")
    route_command(manager, args_list)
    
    # 5. DELETE: Remove a todo
    print("\n5. DELETING TODO:")
    args_delete = create_parser().parse_args(['delete', '2'])
    route_command(manager, args_delete)
    print("   Deleted ID 2: 'Call mom'")
    
    # Show final list
    print("\n   Final list:")
    route_command(manager, args_list)
    
    print("\nDemo completed successfully!")
    print("\nSummary of implemented features:")
    print("- ADD: python main.py add \"Buy milk\" \"Get groceries from store\"")
    print("- LIST: python main.py list -> Shows [ID] Title [Status]")
    print("- UPDATE: python main.py update 1 \"Buy milk and bread\"")
    print("- DELETE: python main.py delete 2")
    print("- COMPLETE: python main.py complete 1 -> Toggles status")


if __name__ == "__main__":
    demo()