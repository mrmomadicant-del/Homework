import constants
import random_ut
import string_ut

print(random_ut.get_random_int(1, 10))
list1 = random_ut.get_random_list(5)
print(list1)

radius = 10
length = 2 * constants.PI * radius
print(length)

print(string_ut.to_upper("привет"))
print(string_ut.is_palindrome("топот"))
print(string_ut.is_palindrome("топор"))