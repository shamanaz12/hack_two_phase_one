"""
Unit tests for the CLI module.
"""
import pytest
import sys
from io import StringIO
from unittest.mock import patch, MagicMock
from src.cli import create_parser, handle_add, handle_list, handle_update, handle_delete, handle_complete, register_handlers
from src.todo import TodoList


class TestParser:
    """Tests for the argument parser."""
    
    def test_parser_creation(self):
        """Test that parser is created with all required subcommands."""
        parser = create_parser()
        
        # Check that parser accepts the basic commands
        args = parser.parse_args(['add', 'Test title'])
        assert args.command == 'add'
        assert args.title == 'Test title'
        
        args = parser.parse_args(['list'])
        assert args.command == 'list'
        
        args = parser.parse_args(['update', '1', 'New title'])
        assert args.command == 'update'
        assert args.id == 1
        assert args.title == 'New title'
        
        args = parser.parse_args(['delete', '1'])
        assert args.command == 'delete'
        assert args.id == 1
        
        args = parser.parse_args(['complete', '1'])
        assert args.command == 'complete'
        assert args.id == 1


class TestHandlers:
    """Tests for CLI command handlers."""
    
    def test_handle_add(self):
        """Test the add command handler."""
        todo_list = TodoList()
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            def __init__(self):
                self.title = "Test title"
                self.description = "Test description"
        
        args = MockArgs()
        handle_add(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert output == "Added todo with ID 1"
        assert len(todo_list.todos) == 1
        assert todo_list.todos[1].title == "Test title"
        assert todo_list.todos[1].description == "Test description"
    
    def test_handle_add_error(self):
        """Test the add command handler with invalid input."""
        todo_list = TodoList()
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args with invalid title
        class MockArgs:
            def __init__(self):
                self.title = ""  # Invalid - empty title
                self.description = "Test description"
        
        args = MockArgs()
        handle_add(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert "Error:" in output
    
    def test_handle_list_empty(self):
        """Test the list command handler with empty list."""
        todo_list = TodoList()
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            pass
        
        args = MockArgs()
        handle_list(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert output == "No todos found."
    
    def test_handle_list_with_items(self):
        """Test the list command handler with items."""
        todo_list = TodoList()
        todo_list.add("Test title", "Test description")
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            pass
        
        args = MockArgs()
        handle_list(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert "[1] Test title ☐" in output
        assert "Description: Test description" in output
    
    def test_handle_update(self):
        """Test the update command handler."""
        todo_list = TodoList()
        todo_list.add("Old title", "Old description")
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            def __init__(self):
                self.id = 1
                self.title = "New title"
                self.description = "New description"
        
        args = MockArgs()
        handle_update(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert output == "Updated todo with ID 1"
        assert todo_list.todos[1].title == "New title"
        assert todo_list.todos[1].description == "New description"
    
    def test_handle_update_nonexistent(self):
        """Test the update command handler with nonexistent ID."""
        todo_list = TodoList()
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            def __init__(self):
                self.id = 999  # Nonexistent ID
                self.title = "New title"
                self.description = "New description"
        
        args = MockArgs()
        handle_update(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Todo with ID 999 does not exist"
    
    def test_handle_delete(self):
        """Test the delete command handler."""
        todo_list = TodoList()
        todo_list.add("Test title", "Test description")
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            def __init__(self):
                self.id = 1
        
        args = MockArgs()
        handle_delete(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert output == "Deleted todo with ID 1"
        assert len(todo_list.todos) == 0
    
    def test_handle_delete_nonexistent(self):
        """Test the delete command handler with nonexistent ID."""
        todo_list = TodoList()
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            def __init__(self):
                self.id = 999  # Nonexistent ID
        
        args = MockArgs()
        handle_delete(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Todo with ID 999 does not exist"
    
    def test_handle_complete(self):
        """Test the complete command handler."""
        todo_list = TodoList()
        todo_list.add("Test title")
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            def __init__(self):
                self.id = 1
        
        args = MockArgs()
        handle_complete(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert "Todo with ID 1 completed" in output
        assert todo_list.todos[1].completed is True
    
    def test_handle_complete_toggle_back(self):
        """Test the complete command handler toggling back to pending."""
        todo_list = TodoList()
        todo_list.add("Test title")
        # First, mark as complete
        todo_list.toggle_complete(1)
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            def __init__(self):
                self.id = 1
        
        args = MockArgs()
        handle_complete(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert "Todo with ID 1 marked as pending" in output
        assert todo_list.todos[1].completed is False
    
    def test_handle_complete_nonexistent(self):
        """Test the complete command handler with nonexistent ID."""
        todo_list = TodoList()
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Mock args
        class MockArgs:
            def __init__(self):
                self.id = 999  # Nonexistent ID
        
        args = MockArgs()
        handle_complete(todo_list, args)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Todo with ID 999 does not exist"


class TestHandlersRegistration:
    """Tests for handler registration."""
    
    def test_register_handlers(self):
        """Test that handlers are registered correctly."""
        todo_list = TodoList()
        parser = create_parser()
        handlers = register_handlers(parser, todo_list)
        
        # Check that all expected handlers are present
        assert 'add' in handlers
        assert 'list' in handlers
        assert 'update' in handlers
        assert 'delete' in handlers
        assert 'complete' in handlers