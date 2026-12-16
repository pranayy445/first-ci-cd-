import pytest
from app import add, greet


def test_greet_normal():
    assert greet("Developer") == "Hello, Developer! Pipeline is live."


def test_greet_trims_whitespace():
    assert greet("  Alice  ") == "Hello, Alice! Pipeline is live."


def test_greet_empty_raises():
    with pytest.raises(ValueError):
        greet("   ")


def test_add():
    assert add(2, 3) == 5
