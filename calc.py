def main(input_str):
    # Разделяем строку на части
    parts = input_str.split()
    
    if len(parts) != 3:
        raise ValueError("Неверный формат выражения")
        
    try:
        num1 = int(parts[0])
        operator = parts[1]
        num2 = int(parts[2])
    except ValueError:
        raise ValueError("Некорректные аргументы")
    
    # Проверяем диапазон чисел
    if not (1 <= num1 <= 10) or not (1 <= num2 <= 10):
        raise ValueError("Числа должны быть от 1 до 10 включительно")
    
    # Проверяем допустимую операцию
    valid_operators = {'+', '-', '*', '/'}
    if operator not in valid_operators:
        raise ValueError(f"Операция '{operator}' не поддерживается")
    
    # Обработка каждой операции отдельно
    result = None
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        # Целочисленное деление, отбрасываем остаток
        result = num1 // num2
    
    return f"{result}"

# Тестируем метод
if __name__ == "__main__":
    import sys
    user_input = input("Введите выражение (например '8 / 2'): ")
    try:
        print(main(user_input))
    except Exception as e:
        print(e)
