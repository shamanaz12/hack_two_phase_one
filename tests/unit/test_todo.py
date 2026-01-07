"""
Unit tests for the Todo and TodoList classes.
"""
import pytest
from src.todo import Todo, TodoList


class TestTodo:
    """Tests for the Todo class."""
    
    def test_create_valid_todo(self):
        """Test creating a valid Todo object."""
        todo = Todo(1, "Test title", "Test description", False)
        assert todo.id == 1
        assert todo.title == "Test title"
        assert todo.description == "Test description"
        assert todo.completed is False
    
    def test_todo_defaults(self):
        """Test Todo object with default values."""
        todo = Todo(1, "Test title")
        assert todo.id == 1
        assert todo.title == "Test title"
        assert todo.description == ""
        assert todo.completed is False
    
    def test_invalid_id(self):
        """Test creating Todo with invalid ID."""
        with pytest.raises(ValueError):
            Todo(0, "Test title")
        
        with pytest.raises(ValueError):
            Todo(-1, "Test title")
        
        with pytest.raises(ValueError):
            Todo("invalid", "Test title")
    
    def test_invalid_title_length(self):
        """Test creating Todo with invalid title length."""
        # Too short
        with pytest.raises(ValueError):
            Todo(1, "")
        
        # Too long (over 100 characters)
        with pytest.raises(ValueError):
            Todo(1, "a" * 101)
    
    def test_invalid_title_type(self):
        """Test creating Todo with invalid title type."""
        with pytest.raises(ValueError):
            Todo(1, 123)
    
    def test_invalid_description_type(self):
        """Test creating Todo with invalid description type."""
        with pytest.raises(ValueError):
            Todo(1, "Test title", 123)
    
    def test_invalid_completed_type(self):
        """Test creating Todo with invalid completed type."""
        with pytest.raises(ValueError):
            Todo(1, "Test title", "Test description", "invalid")
    
    def test_update_todo(self):
        """Test updating a Todo object."""
        todo = Todo(1, "Old title", "Old description", False)
        
        todo.update("New title", "New description")
        assert todo.title == "New title"
        assert todo.description == "New description"
        
        todo.update("Another title")
        assert todo.title == "Another title"
        assert todo.description == "New description"  # Should remain unchanged
    
    def test_update_with_invalid_values(self):
        """Test updating Todo with invalid values."""
        todo = Todo(1, "Test title")
        
        with pytest.raises(ValueError):
            todo.update("a" * 101)  # Title too long
        
        with pytest.raises(ValueError):
            todo.update(description=123)  # Invalid description type


class TestTodoList:
    """Tests for the TodoList class."""
    
    def test_initial_state(self):
        """Test initial state of TodoList."""
        todo_list = TodoList()
        assert len(todo_list.todos) == 0
        assert todo_list.next_id == 1
    
    def test_add_todo(self):
        """Test adding a todo to the list."""
        todo_list = TodoList()
        
        new_id = todo_list.add("Test title", "Test description")
        assert new_id == 1
        assert len(todo_list.todos) == 1
        assert 1 in todo_list.todos
        assert todo_list.todos[1].title == "Test title"
        assert todo_list.todos[1].description == "Test description"
        assert todo_list.todos[1].completed is False
        
        # Test that next_id incremented
        assert todo_list.next_id == 2
    
    def test_add_todo_without_description(self):
        """Test adding a todo without description."""
        todo_list = TodoList()
        
        new_id = todo_list.add("Test title")
        assert new_id == 1
        assert todo_list.todos[1].description == ""
    
    def test_get_existing_todo(self):
        """Test getting an existing todo."""
        todo_list = TodoList()
        todo_list.add("Test title", "Test description")
        
        todo = todo_list.get(1)
        assert todo.id == 1
        assert todo.title == "Test title"
        assert todo.description == "Test description"
    
    def test_get_nonexistent_todo(self):
        """Test getting a nonexistent todo."""
        todo_list = TodoList()
        
        with pytest.raises(KeyError):
            todo_list.get(999)
    
    def test_list_all_todos(self):
        """Test listing all todos."""
        todo_list = TodoList()
        todo_list.add("Title 1", "Description 1")
        todo_list.add("Title 2", "Description 2")
        
        todos = todo_list.list_all()
        assert len(todos) == 2
        
        titles = [todo.title for todo in todos]
        assert "Title 1" in titles
        assert "Title 2" in titles
    
    def test_empty_list_all(self):
        """Test listing all todos when list is empty."""
        todo_list = TodoList()
        
        todos = todo_list.list_all()
        assert len(todos) == 0
    
    def test_update_existing_todo(self):
        """Test updating an existing todo."""
        todo_list = TodoList()
        todo_list.add("Old title", "Old description")
        
        result = todo_list.update(1, "New title", "New description")
        assert result is True
        assert todo_list.todos[1].title == "New title"
        assert todo_list.todos[1].description == "New description"
    
    def test_update_nonexistent_todo(self):
        """Test updating a nonexistent todo."""
        todo_list = TodoList()
        
        result = todo_list.update(999, "New title", "New description")
        assert result is False
    
    def test_update_partial(self):
        """Test updating only title or description."""
        todo_list = TodoList()
        todo_list.add("Old title", "Old description")
        
        # Update only title
        todo_list.update(1, title="New title")
        assert todo_list.todos[1].title == "New title"
        assert todo_list.todos[1].description == "Old description"
        
        # Update only description
        todo_list.update(1, description="New description")
        assert todo_list.todos[1].title == "New title"
        assert todo_list.todos[1].description == "New description"
    
    def test_delete_existing_todo(self):
        """Test deleting an existing todo."""
        todo_list = TodoList()
        todo_list.add("Test title", "Test description")
        
        result = todo_list.delete(1)
        assert result is True
        assert len(todo_list.todos) == 0
        assert 1 not in todo_list.todos
    
    def test_delete_nonexistent_todo(self):
        """Test deleting a nonexistent todo."""
        todo_list = TodoList()
        
        result = todo_list.delete(999)
        assert result is False
    
    def test_toggle_complete(self):
        """Test toggling completion status."""
        todo_list = TodoList()
        todo_list.add("Test title")
        
        # Initially should be False
        assert todo_list.todos[1].completed is False
        
        # Toggle to True
        result = todo_list.toggle_complete(1)
        assert result is True
        assert todo_list.todos[1].completed is True
        
        # Toggle back to False
        result = todo_list.toggle_complete(1)
        assert result is True
        assert todo_list.todos[1].completed is False
    
    def test_toggle_nonexistent_todo(self):
        """Test toggling completion status of nonexistent todo."""
        todo_list = TodoList()
        
        result = todo_list.toggle_complete(999)
        assert result is False