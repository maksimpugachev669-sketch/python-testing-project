# Файл: test_calc_param.py
import pytest
from calc_logic import add, subtract, multiply, divide

# === Параметризованные тесты ===

@pytest.mark.parametrize("x, y, expected", [
    (2, 3, 5),
    (-1, 1, 0),
    (0, 0, 0),
    (100, 200, 300),
    (-5, -3, -8),
])
def test_add(x, y, expected):
    assert add(x, y) == expected

@pytest.mark.parametrize("x, y, expected", [
    (10, 5, 5),
    (0, 5, -5),
    (100, 50, 50),
    (-3, -2, -1),
])
def test_subtract(x, y, expected):
    assert subtract(x, y) == expected

@pytest.mark.parametrize("x, y, expected", [
    (2, 3, 6),
    (0, 5, 0),
    (-2, 3, -6),
    (10, 10, 100),
])
def test_multiply(x, y, expected):
    assert multiply(x, y) == expected

@pytest.mark.parametrize("x, y, expected", [
    (10, 2, 5.0),
    (9, 3, 3.0),
    (0, 5, 0.0),
    (-10, 2, -5.0),
])
def test_divide(x, y, expected):
    assert divide(x, y) == expected

@pytest.mark.parametrize("x, y", [
    (5, 0),
    (0, 0),
    (-10, 0),
])
def test_divide_by_zero(x, y):
    assert divide(x, y) == "Ошибка: деление на ноль!"
