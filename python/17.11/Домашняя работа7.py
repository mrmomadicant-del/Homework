"""Задание 1"""
def show_quote():
    print("“Don't compare yourself with anyone in this world…")
    print("if you do so, you are insulting yourself.”")
    print("\t\t\t\t\tBill Gates")
show_quote()

"""Задание 2"""
def numbers(a, b):
    start = min(a, b)
    end = max(a, b)
    for i in range(start + 1, end):
        if i % 2 == 0:
            print(i, end=" ")
    print()
numbers(2, 10)

"""Задание 3"""

"---"

"""Задание 4"""
def five(a, b, c, d, e):
    return min(a, b, c, d, e)
print(five(12, 4, 29, -3, 8))

"""Задание 5"""
def diapazon(start, end):
    if start > end:
        start, end = end, start
    result = 1
    for i in range(start, end + 1):
        result *= i
    return result
print(diapazon(5, 1))

"""Задание 6"""
def digits(number):
    return len(str(abs(number)))
print(digits(1111))

"""Задание 7"""

"---"