"""Задание 1"""
def min_index(numbers):
    if not numbers:
        return -1
    return numbers.index(min(numbers))
print(min_index([10, 4, 2, 8, 2, 15]))

"""Задание 2"""
def sort_numbers_list(numbers_str):
    words = numbers_str.split()
    
    numbers = []
    for w in words:
        numbers.append(int(w))
        
    numbers.sort()
    return numbers

print(sort_numbers_list("42 5 100 -3 12"))

