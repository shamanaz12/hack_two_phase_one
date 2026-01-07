from rich_menu import Menu
from src.cli import TodoCLI

menu = Menu(
    "➕ Add Todo",
    "📋 List Todos", 
    "✅ Complete Todo",
    "✏️ Update Todo",
    "🗑️ Delete Todo",
    "❌ Exit"
)

cli = TodoCLI()

match menu.ask():
    case "➕ Add Todo":
        title = input("Title: ")
        desc = input("Description: ")
        cli.add_todo(title, desc)
    case "📋 List Todos":
        cli.list_todos()
    case "✅ Complete Todo":
        id = input("Todo ID: ")
        cli.complete_todo(id)
    case "✏️ Update Todo":
        id = input("Todo ID: ")
        new_title = input("New title: ")
        cli.update_todo(id, new_title)
    case "🗑️ Delete Todo":
        id = input("Todo ID: ")
        cli.delete_todo(id)
    case "❌ Exit":
        exit()


https://github.com/shamanaz12/hack_two_phase_one

