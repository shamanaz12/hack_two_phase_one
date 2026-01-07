import sys
import argparse
from todo import TodoList

def run_cli(todo_list):
    parser = argparse.ArgumentParser(description="Todo CLI")
    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # ADD
    add_parser = subparsers.add_parser('add', help='Add todo')
    add_parser.add_argument('title', help='Todo title')
    add_parser.add_argument('--description', '-d', help='Todo description', default="")

    # LIST
    subparsers.add_parser('list', help='List todos')

    # SHOW
    show_parser = subparsers.add_parser('show', help='Show details of a specific todo')
    show_parser.add_argument('id', type=int, help='Todo ID')

    # COMPLETE
    complete_parser = subparsers.add_parser('complete', help='Complete todo')
    complete_parser.add_argument('id', type=int, help='Todo ID')

    # UPDATE
    update_parser = subparsers.add_parser('update', help='Update todo')
    update_parser.add_argument('id', type=int, help='Todo ID')
    update_parser.add_argument('--title', '-t', help='New title', default=None)
    update_parser.add_argument('--description', '-d', help='New description', default=None)

    # DELETE
    delete_parser = subparsers.add_parser('delete', help='Delete todo')
    delete_parser.add_argument('id', type=int, help='Todo ID')

    # Parse arguments from command line
    try:
        args = parser.parse_args()
    except SystemExit:
        # argparse calls sys.exit() when it encounters an error or --help
        # We catch this to prevent the whole program from exiting
        return

    if args.command == 'add':
        todo_list.add(args.title, args.description)
        print(f"✅ Added: '{args.title}'")
    elif args.command == 'list':
        todos = todo_list.list_all()
        if not todos:
            print("loh No todos found.")
        else:
            for i, todo in enumerate(todos, 1):
                status = "✅" if todo.completed else "☐"
                if todo.description:
                    print(f"[{i}] {todo.title} - {todo.description} {status}")
                else:
                    print(f"[{i}] {todo.title} {status}")
    elif args.command == 'show':
        try:
            todo = todo_list.get(args.id)
            status = "Completed" if todo.completed else "Pending"
            print(f"ID: {todo.id}")
            print(f"Title: {todo.title}")
            print(f"Description: {todo.description}")
            print(f"Status: {status}")
        except KeyError:
            print(f"❌ Todo with ID {args.id} not found")
    elif args.command == 'complete':
        todo_list.toggle_complete(args.id)
        print(f"✅ Todo #{args.id} completed!")
    elif args.command == 'update':
        todo_list.update(args.id, args.title, args.description)
        print(f"✅ Todo #{args.id} updated!")
    elif args.command == 'delete':
        todo_list.delete(args.id)
        print(f"🗑️ Todo #{args.id} deleted!")