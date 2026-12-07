"""Задание 1"""
def show():
    print("“Don't let the noise of others' opinions")
    print("drown out your own inner voice.”")
    print("\t\t\t\tSteve Jobs")
show()

"""Задание 2"""
def numbers(a, b):
    start = min(a, b) + 1
    end = max(a, b)
    for num in range(start, end):
        if num % 2 != 0:
            print(num, end=" ")
    print()
numbers(10, 2)

"""Задание 3"""

"---"

"""Задание 4"""
def max_of_four(v, g, c, d):
    return max(v, g, c, d)
print(max_of_four(12, 45, 7, 33))

"""Задание 5"""
def sum_range(m, x):
    start = min(m, x)
    end = max(m, x)
    return sum(range(start, end + 1))
print(sum_range(1, 5))

"""Задание 6"""
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
print(is_prime(11))

"""Задание 7"""

"---"



