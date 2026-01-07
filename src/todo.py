"""
Todo and TodoList classes for the Todo CLI application.
"""
from typing import Optional


class Todo:
    """
    Represents a single todo item.
    """
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Todo object.

        Args:
            id: Unique identifier for the todo
            title: Title of the todo
            description: Optional description of the todo
            completed: Whether the todo is completed (default: False)
        """
        if not isinstance(id, int) or id <= 0:
            raise ValueError("ID must be a positive integer")

        if not isinstance(title, str) or len(title) == 0 or len(title) > 100:
            raise ValueError("Title must be a non-empty string with max 100 characters")

        if not isinstance(description, str):
            raise ValueError("Description must be a string")

        if not isinstance(completed, bool):
            raise ValueError("Completed must be a boolean")

        self.id = id
        self.title = titlep.
        Args:
            title: New title (optional)
            description: New description (optional)
        """
        if title is not None:
            if not isinstance(title, str) or len(title) == 0 or len(title) > 100:
                raise ValueError("Title must be a non-empty string with max 100 characters")
            self.title = title

        if description is not None:
            if not isinstance(description, str):
                raise ValueError("Description must be a string")
            self.description = description


class TodoList:
    """
    Manages a collection of Todo items.
    """
    def __init__(self):
        """
        Initialize an empty TodoList.
        """
        self.todos = {}
        self.next_id = 1

    def add(self, title: str, description: str = "") -> int:
        """
        Add a new todo to the list.

        Args:
            title: Title of the new todo
            description: Optional description of the new todo

        Returns:
            The ID of the newly created todo
        """
        new_id = self.next_id
        self.next_id += 1
        self.todos[new_id] = Todo(new_id, title, description)
        return new_id

    def get(self, id: int) -> Todo:
        """
        Get a specific todo by ID.

        Args:
            id: ID of the todo to retrieve

        Returns:
            The Todo object

        Raises:
            KeyError: If no todo with the given ID exists
        """
        if id not in self.todos:
            raise KeyError(f"Todo with ID {id} does not exist")
        return self.todos[id]

    def list_all(self) -> list:
        """
        Get a list of all todos.

        Returns:
            A list of all Todo objects
        """
        return list(self.todos.values())

    def update(self, id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update a todo's title and/or description.

        Args:
            id: ID of the todo to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if the todo was updated, False if it didn't exist
        """
        try:
            todo = self.get(id)
            todo.update(title, description)
            return True
        except KeyError:
            return False

    def delete(self, id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            id: ID of the todo to delete

        Returns:
            True if the todo was deleted, False if it didn't exist
        """
        if id in self.todos:
            del self.todos[id]
            return True
        return False

    def toggle_complete(self, id: int) -> bool:
        """
        Toggle the completion status of a todo.

        Args:
            id: ID of the todo to toggle

        Returns:
            True if the todo was toggled, False if it didn't exist
        """
        try:
            todo = self.get(id)
            todo.completed = not todo.completed
            return True
        except KeyError:
            return False
