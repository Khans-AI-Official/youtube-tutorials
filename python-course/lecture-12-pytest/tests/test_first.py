import pytest


def add(a, b):
    return a + b


def test_add_numbers():
    assert add(2, 3) == 5


def test_add_strings():
    assert add("py", "test") == "pytest"


def test_add_floats():
    assert add(0.1, 0.2) == pytest.approx(0.3)
