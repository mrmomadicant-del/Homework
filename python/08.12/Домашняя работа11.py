"Задание 1"
fruits = {"apple": 3, "pear": 5}
print(fruits)

"""Задание 2"""
data = {"a": 10, "b": 20}
total =  sum(data.values())
print(total)

"""Задание 3"""
fruits = {"apple2": 3, "pear2": 5}
key = input("Введите ключ: ")
if key in fruits:
    print("Ключ есть")
else:
    print("Ключа нет")
    
"""Задание 4"""
name1 = {"a2": 1, "b2": 2}
name2 = {"b2": 3, "c2": 4}
fusion = name1 | name2
print(fusion)

"""Задание 5"""
data2 = {"a3": 10, "b3": 25, "c3": 7}
max_key = max(data2, key=data2.get)
print(max_key)