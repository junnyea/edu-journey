"""Tests for main module."""

from family_edu.main import greet


def test_greet_with_valid_input():
    """Test that greet returns expected result with valid input."""
    # Arrange
    name = "Alice"

    # Act
    result = greet(name)

    # Assert
    assert result == "Hello, Alice!"


def test_greet_with_empty_string():
    """Test that greet handles empty string."""
    # Arrange
    name = ""

    # Act
    result = greet(name)

    # Assert
    assert result == "Hello, !"
