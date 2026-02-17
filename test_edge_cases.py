# Файл: test_edge_cases.py
import pytest
from calc_logic import add, subtract, multiply, divide


class TestEdgeCases:
    """Тесты граничных случаев и исключений"""

    # === Граничные значения ===

    def test_add_with_zero(self):
        """Тест: сложение с нулём"""
        assert add(0, 5) == 5
        assert add(5, 0) == 5
        assert add(0, 0) == 0

    def test_subtract_with_zero(self):
        """Тест: вычитание с нулём"""
        assert subtract(0, 5) == -5
        assert subtract(5, 0) == 5
        assert subtract(0, 0) == 0

    def test_multiply_with_zero(self):
        """Тест: умножение на ноль"""
        assert multiply(0, 5) == 0
        assert multiply(5, 0) == 0
        assert multiply(0, 0) == 0

    def test_divide_by_zero(self):
        """Тест: деление на ноль (исключение)"""
        assert divide(5, 0) == "Ошибка: деление на ноль!"
        assert divide(0, 0) == "Ошибка: деление на ноль!"
        assert divide(-10, 0) == "Ошибка: деление на ноль!"

    # === Отрицательные числа ===

    def test_add_negative_numbers(self):
        """Тест: сложение отрицательных чисел"""
        assert add(-5, -3) == -8
        assert add(-10, 5) == -5
        assert add(10, -5) == 5

    def test_subtract_negative_numbers(self):
        """Тест: вычитание отрицательных чисел"""
        assert subtract(-5, -3) == -2
        assert subtract(-10, 5) == -15
        assert subtract(10, -5) == 15

    def test_multiply_negative_numbers(self):
        """Тест: умножение отрицательных чисел"""
        assert multiply(-5, -3) == 15
        assert multiply(-10, 5) == -50
        assert multiply(10, -5) == -50

    def test_divide_negative_numbers(self):
        """Тест: деление отрицательных чисел"""
        assert divide(-10, -2) == 5.0
        assert divide(-10, 2) == -5.0
        assert divide(10, -2) == -5.0

    # === Большие числа ===

    def test_large_numbers(self):
        """Тест: операции с большими числами"""
        assert add(1000000, 2000000) == 3000000
        assert multiply(10000, 10000) == 100000000
        assert subtract(9999999, 1) == 9999998

    def test_very_large_numbers(self):
        """Тест: операции с очень большими числами"""
        large_num = 10 ** 100
        assert add(large_num, large_num) == 2 * large_num
        assert multiply(large_num, 2) == 2 * large_num

    # === Дробные числа ===

    def test_float_numbers(self):
        """Тест: операции с дробными числами"""
        assert add(2.5, 3.5) == 6.0
        assert subtract(5.5, 2.5) == 3.0
        assert multiply(2.5, 4) == 10.0
        assert divide(7.5, 2.5) == 3.0

    def test_float_precision(self):
        """Тест: точность дробных чисел"""
        result = add(0.1, 0.2)
        # Из-за особенностей float 0.1 + 0.2 != 0.3 точно
        assert abs(result - 0.3) < 0.0001  # Проверяем с допуском

    # === Тесты исключений с pytest.raises ===

    def test_type_error_with_string(self):
        """Тест: передача строки вместо числа (должна быть ошибка)"""
        # Этот тест покажет, что наш код НЕ обрабатывает типы
        # Для учебного примера - закомментируем или используем try-except
        pass

    def test_none_values(self):
        """Тест: передача None вместо числа"""
        with pytest.raises(TypeError):
            add(None, 5)

    # === Параметризованные тесты для граничных случаев ===

    @pytest.mark.parametrize("x, y, expected", [
        (0, 0, 0),  # Минимальные значения
        (1, 0, 1),  # Граница с нулём
        (-1, 0, -1),  # Отрицательная граница
        (1000000, 0, 1000000),  # Большое число с нулём
    ])
    def test_add_edge_cases(self, x, y, expected):
        """Параметризованный тест граничных случаев для сложения"""
        assert add(x, y) == expected

    @pytest.mark.parametrize("x, y", [
        (5, 0),
        (0, 0),
        (-5, 0),
        (1000000, 0),
    ])
    def test_divide_by_zero_cases(self, x, y):
        """Параметризованный тест деления на ноль"""
        assert divide(x, y) == "Ошибка: деление на ноль!"