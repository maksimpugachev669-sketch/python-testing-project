# Файл: calc_external.py
import requests
from datetime import datetime
from calc_logic import add, multiply


def get_currency_rate():
    """Получает курс валют из внешнего API"""
    response = requests.get("https://api.exchangerate.com/latest")
    return response.json()["rates"]["USD"]


def get_current_timestamp():
    """Возвращает текущую метку времени"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def calculate_with_logging(num1, num2, operation):
    """Выполняет расчёт с логированием времени"""
    timestamp = get_current_timestamp()
    print(f"[{timestamp}] Выполняется операция: {operation}")

    if operation == '+':
        result = add(num1, num2)
    elif operation == '*':
        result = multiply(num1, num2)
    else:
        result = None

    print(f"[{timestamp}] Результат: {result}")
    return result


def calculate_with_currency(num1, num2, rate=None):
    """Выполняет расчёт с конвертацией валюты"""
    if rate is None:
        rate = get_currency_rate()

    result = add(num1, num2)
    return result * rate