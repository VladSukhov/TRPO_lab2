def add(a, b):
    """
    Сложение двух чисел.
    
    Args:
        a: Первое число
        b: Второе число
    
    Returns:
        Сумма a и b
    
    Example:
        >>> add(2, 3)
        5
    """
    return a + b

def multiply(a, b):
    """
    Умножение двух чисел.
    
    Args:
        a: Первое число
        b: Второе число
    
    Returns:
        Произведение a и b
    
    Example:
        >>> multiply(4, 5)
        20
    """
    return a * b

def divide(a, b):
    """
    Деление двух чисел.
    
    Args:
        a: Делимое
        b: Делитель
    
    Returns:
        Частное a и b
    
    Raises:
        ValueError: Если b равно нулю
    
    Example:
        >>> divide(10, 2)
        5.0
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
    
def power(base, exponent):
    """
    Возведение в степень.
    
    Args:
        base: Основание
        exponent: Показатель степени
    
    Returns:
        base в степени exponent
    
    Example:
        >>> power(2, 3)
        8
    """
    return base ** exponent
