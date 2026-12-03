"""Задание 1"""
def list1(numbers):
    min_value = min(numbers)
    return numbers.index(min_value)
print(list1([1, 3, 5, 7]))

"""Задание 2"""

"---"

"""Задание 3"""
def sortirovka(stroka):
    if not stroka.strip():
        return ""
    numbers2 = sorted(map(int, stroka.split()))
    result = ""
    for number in numbers2:
        result += str(number) + " "
    return result.strip()
print(sortirovka("5 8 1 4 3 -1 0"))
