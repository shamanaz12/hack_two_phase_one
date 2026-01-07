"""
Unit tests for the main application entry point.
"""
import pytest
import sys
from unittest.mock import patch, MagicMock
from src.main import main
from src.todo import TodoList


class TestMain:
    """Tests for the main function."""
    
    @patch('src.main.run_cli')
    @patch('src.main.TodoList')
    def test_main_calls_run_cli(self, mock_todo_list_class, mock_run_cli):
        """Test that main function creates TodoList and calls run_cli."""
        # Mock the TodoList instance
        mock_todo_list_instance = MagicMock(spec=TodoList)
        mock_todo_list_class.return_value = mock_todo_list_instance
        
        # Call main
        main()
        
        # Verify that TodoList was instantiated
        mock_todo_list_class.assert_called_once()
        
        # Verify that run_cli was called with the TodoList instance
        mock_run_cli.assert_called_once_with(mock_todo_list_instance)