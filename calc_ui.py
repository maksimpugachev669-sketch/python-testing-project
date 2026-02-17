# Файл: calc_ui.py

def get_user_input():
    """Запрашивает у пользователя данные для расчёта"""
    try:
        num1 = float(input("Введите первое число: "))
        operation = input("Введите операцию (+, -, *, /): ")
        num2 = float(input("Введите второе число: "))
        return num1, operation, num2
    except ValueError:
        return None, None, None

def display_result(result):
    """Выводит результат пользователю"""
    print(f"Результат: {result}")
    return result

def get_operation_choice():
    """Возвращает выбранную операцию"""
    choices = {'1': '+', '2': '-', '3': '*', '4': '/'}
    choice = input("Выберите операцию (1-4): ")
    return choices.get(choice, None)