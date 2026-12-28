import pytest
from calculator import add, subtract, multiply, divide, is_even , is_positive

def test_add():
    assert add(2,3) == 5
    assert add(-2,5) == 3
    assert add(1,2) == 3

def test_subtract():
    assert subtract(10,5) == 5
    assert subtract(5,10) == -5
    assert subtract(0,0) == 0

def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-2, 3) == -6
    assert multiply(0, 5) == 0

def test_divide():
    assert divide(10, 2) == 5
    assert divide(9, 3) == 3
    assert divide(-8, 2) == -4
    assert divide(0, 5) == 0

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)

def test_is_even():
    assert is_even(4) is True
    assert is_even(7) is False
    assert is_even(0) is True

def test_is_positive():
    assert is_positive(10) is True
    assert is_positive(-5) is False
    assert is_positive(0) is False