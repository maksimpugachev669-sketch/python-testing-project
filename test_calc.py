# Файл: test_calc.py
import pytest
from calc_logic import add, subtract, multiply, divide

# Тест на сложение
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

# Тест на вычитание
def test_subtract():
    assert subtract(5, 3) == 2

# Тест на умножение
def test_multiply():
    assert multiply(4, 2) == 8

# Тест на деление
def test_divide():
    assert divide(10, 2) == 5.0

# Тест на деление на ноль
def test_divide_by_zero():
    assert divide(5, 0) == "Ошибка: деление на ноль!"