import random

def get_random_int(start, end):
    """Генерирует случайное целое число в заданном диапазоне [start, end]."""
    return random.randint(start, end)

def get_random_list(count, start=1, end=100):
    """Генерирует список случайных чисел заданной длины."""
    return [random.randint(start, end) for _ in range(count)]

def shuffle_list(items):
    """Перемешивает элементы списка и возвращает новый перемешанный список."""
    shuffled = items.copy()
    random.shuffle(shuffled)
    return shuffled
