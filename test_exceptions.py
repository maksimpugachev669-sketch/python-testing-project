# Файл: test_exceptions.py
import pytest
from calc_logic import add, subtract, multiply, divide


class TestExceptions:
    """Тесты для проверки обработки исключений"""

    def test_divide_by_zero_returns_error_message(self):
        """Тест: деление на ноль возвращает сообщение об ошибке"""
        result = divide(10, 0)
        assert result == "Ошибка: деление на ноль!"
        assert isinstance(result, str)

    def test_add_with_none_raises_typeerror(self):
        """Тест: сложение с None вызывает TypeError"""
        with pytest.raises(TypeError):
            add(None, 5)

    def test_add_with_string_raises_typeerror(self):
        """Тест: сложение со строкой вызывает TypeError"""
        with pytest.raises(TypeError):
            add("5", 3)

    def test_subtract_with_dict_raises_typeerror(self):
        """Тест: вычитание со словарём вызывает TypeError"""
        with pytest.raises(TypeError):
            subtract({"key": "value"}, 5)

    def test_divide_with_string_raises_typeerror(self):
        """Тест: деление со строкой вызывает TypeError"""
        with pytest.raises(TypeError):
            divide("10", "2")

    def test_multiply_with_list_does_not_raise(self):
        """Тест: умножение списка на число РАБОТАЕТ"""
        result = multiply([1, 2], 3)
        assert result == [1, 2, 1, 2, 1, 2]

    def test_multiply_with_string_does_not_raise(self):
        """Тест: умножение строки на число РАБОТАЕТ"""
        result = multiply("ab", 3)
        assert result == "ababab"

    @pytest.mark.parametrize("func, args", [
        (add, (None, 5)),
        (add, (5, None)),
        (add, (None, None)),
        (subtract, (None, 5)),
        (subtract, ("text", 5)),
        (divide, (None, 2)),
        (divide, ("10", "2")),
        (divide, ([], {})),
    ])
    def test_various_type_errors(self, func, args):
        """Параметризованный тест различных TypeError"""
        with pytest.raises(TypeError):
            func(*args)

    @pytest.mark.parametrize("func, args, expected", [
        (multiply, ([1, 2], 3), [1, 2, 1, 2, 1, 2]),
        (multiply, ("ab", 3), "ababab"),
        (multiply, (5, "x"), "xxxxx"),
    ])
    def test_multiply_special_cases_work(self, func, args, expected):
        """Параметризованный тест: умножение списков и строк работает"""
        result = func(*args)
        assert result == expected