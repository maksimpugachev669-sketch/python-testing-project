# Файл: test_integration.py
import pytest
from calc_main import calculate, run_calculation
from calc_logic import add, divide
from calc_ui import display_result
from io import StringIO
import sys


class TestIntegration:
    """Интеграционные тесты для взаимодействия модулей"""

    def test_logic_and_main_integration(self):
        """Тест: calc_logic + calc_main работают вместе"""
        result = calculate(10, '+', 5)
        assert result == 15
        assert result == add(10, 5)  # Проверяем, что main правильно использует logic

    def test_main_with_division(self):
        """Тест: calc_main + calc_logic для деления"""
        result = calculate(20, '/', 4)
        assert result == 5.0

    def test_main_handles_zero_division(self):
        """Тест: обработка деления на ноль через все модули"""
        result = calculate(10, '/', 0)
        assert result == "Ошибка: деление на ноль!"

    def test_main_invalid_operation(self):
        """Тест: неверная операция в главном модуле"""
        result = calculate(5, '%', 2)
        assert result == "Ошибка: Неверная операция!"

    def test_full_pipeline_with_output(self):
        """Тест: полный цикл с перехватом вывода"""
        # Перехватываем вывод в консоль
        captured = StringIO()
        sys.stdout = captured

        result = run_calculation(8, '*', 3)

        # Возвращаем вывод обратно
        sys.stdout = sys.__stdout__

        output = captured.getvalue()
        assert result == 24
        assert "Результат: 24" in output

    def test_multiple_operations_sequence(self):
        """Тест: последовательность операций (сценарий использования)"""
        operations = [
            (10, '+', 5, 15),
            (10, '-', 5, 5),
            (10, '*', 5, 50),
            (10, '/', 5, 2.0),
        ]

        for num1, op, num2, expected in operations:
            result = calculate(num1, op, num2)
            assert result == expected, f"Failed for {num1} {op} {num2}"