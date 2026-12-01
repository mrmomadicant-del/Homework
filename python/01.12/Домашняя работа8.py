"""Задача 1"""
student = {
    "name": "Анна",
    "age": 18,
    "group": "ИС-11"
}
print("Имя:", (student["name"]))
print("Возраст:", (student["age"]))
print("Группа:", (student["group"]))

"""Задача 2"""
product = {
    "name2": "Тетрадь",
    "price": 40
}
product["price"] = 55
product["count"] = 3
print("name:", (product["name2"]), "price:", (product["price"]), "count:", (product["count"]))

"""Задача 3"""
words = {
    "cat": "кот",
    "dog": "собака",
    "book": "книга"
}
print(words.get("book"))
print(words.get("sun", "Перевод не найден"))

"""Задача 4"""
backpack = {
    "блокнот": 3,
    "ручка": 2,
    "яблоко": 1
}
del backpack["яблоко"]

if "яблоко" in backpack:
    print(backpack["яблоко"])
else:
    print("False")
print(len(backpack))

"""Задача 5"""
prices = {
    "хлеб": 50,
    "молоко": 90,
    "сыр": 150
}
for product, price in prices.items():
    print(product, "-", price, "руб.")
    