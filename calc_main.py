# Файл: calc_main.py

from calc_logic import add, subtract, multiply, divide
from calc_ui import display_result

def calculate(num1, operation, num2):
    """Выполняет расчёт на основе операции"""
    if operation == '+':
        return add(num1, num2)
    elif operation == '-':
        return subtract(num1, num2)
    elif operation == '*':
        return multiply(num1, num2)
    elif operation == '/':
        return divide(num1, num2)
    else:
        return "Ошибка: Неверная операция!"

def run_calculation(num1, operation, num2):
    """Запускает полный цикл расчёта с выводом результата"""
    result = calculate(num1, operation, num2)
    display_result(result)
    return result