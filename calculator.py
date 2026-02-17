print("Простой калькулятор")
print("Доступные операции: +, -, *, /")

# Получаем данные от пользователя
num1 = float(input("Введите первое число: "))
op = input("Введите операцию (+, -, *, /): ")
num2 = float(input("Введите второе число: "))

result = 0

# Выполняем операцию
if op == '+':
    result = num1 + num2
elif op == '-':
    result = num1 - num2
elif op == '*':
    result = num1 * num2
elif op == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        print("Ошибка: Деление на ноль!")
        exit() # Завершаем программу при ошибке
else:
    print("Ошибка: Неверная операция!")
    exit()

print(f"Результат: {result}")