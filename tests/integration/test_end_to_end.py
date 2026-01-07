"""
Integration tests for the Todo CLI application.
"""
import sys
import subprocess
from src.todo import TodoList
from src.cli import run_cli
from io import StringIO
from unittest.mock import patch


class TestEndToEnd:
    """End-to-end integration tests for the CLI application."""
    
    def test_full_workflow(self):
        """Test the complete workflow of the application."""
        # Create a fresh TodoList
        todo_list = TodoList()
        
        # Test adding a todo
        new_id = todo_list.add("Buy milk", "Get groceries from store")
        assert new_id == 1
        assert len(todo_list.todos) == 1
        assert todo_list.todos[1].title == "Buy milk"
        assert todo_list.todos[1].description == "Get groceries from store"
        assert todo_list.todos[1].completed is False
        
        # Test listing todos
        todos = todo_list.list_all()
        assert len(todos) == 1
        assert todos[0].id == 1
        
        # Test updating a todo
        success = todo_list.update(1, "Buy milk and bread", "Get groceries and bakery items")
        assert success is True
        assert todo_list.todos[1].title == "Buy milk and bread"
        assert todo_list.todos[1].description == "Get groceries and bakery items"
        
        # Test toggling completion status
        initial_status = todo_list.todos[1].completed
        success = todo_list.toggle_complete(1)
        assert success is True
        assert todo_list.todos[1].completed != initial_status
        
        # Toggle back to original status
        success = todo_list.toggle_complete(1)
        assert success is True
        assert todo_list.todos[1].completed == initial_status
        
        # Test deleting a todo
        success = todo_list.delete(1)
        assert success is True
        assert len(todo_list.todos) == 0
        assert 1 not in todo_list.todos
    
    def test_cli_integration(self):
        """Test CLI integration with mocked arguments."""
        # This test simulates calling the CLI with different commands
        
        # Capture stdout to verify output
        captured_output = StringIO()
        
        # Test the list command with an empty list
        todo_list = TodoList()
        
        with patch('sys.argv', ['main.py', 'list']), \
             patch('sys.stdout', new=captured_output):
            try:
                # Temporarily redirect stdout
                original_stdout = sys.stdout
                sys.stdout = captured_output
                
                # Create a mock parser and handlers for this test
                from src.cli import create_parser, register_handlers
                parser = create_parser()
                handlers = register_handlers(parser, todo_list)
                
                # Manually call the list handler
                from src.cli import handle_list
                class MockArgs:
                    command = 'list'
                
                handle_list(todo_list, MockArgs())
                
                # Restore stdout
                sys.stdout = original_stdout
                
                output = captured_output.getvalue()
                assert "No todos found." in output
                
            except SystemExit:
                # Expected when no command is provided or invalid command
                sys.stdout = original_stdout
                pass  # Continue with other tests
    
    def test_error_handling(self):
        """Test error handling for invalid operations."""
        todo_list = TodoList()
        
        # Test updating a non-existent todo
        result = todo_list.update(999, "New title")
        assert result is False
        
        # Test deleting a non-existent todo
        result = todo_list.delete(999)
        assert result is False
        
        # Test toggling completion of a non-existent todo
        result = todo_list.toggle_complete(999)
        assert result is False
        
        # Test getting a non-existent todo
        try:
            todo_list.get(999)
            assert False, "Expected KeyError was not raised"
        except KeyError:
            pass  # Expected behavior