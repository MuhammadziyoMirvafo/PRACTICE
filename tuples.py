''' Tuple
(1) What is tuple: typle vs list
(2) Unpacking arguments
(3) zip
'''

print(" ==== What is tuple: typle vs list ===== ")
# Java/PHP/NodeJS array => Python list

# literal
numbs = [3, 5, 1, 2]
# car_dict = {"brand": "Ferrari", "year": 1995}
# print("numbs:", numbs)

# constructor
letters = list("Hello World!")
# person_dict = dict(name="Martin", age=35)         # dict, list > bular classlar

# print("letters:", letters)

fruits = ["apple", "kiwi", "banana", "lemon"]
print("before fruits:", fruits)

fruits[2] = "melon"
# o'zimiz istagan meva o'rniga boshqasini ikiritish mumkin.
print("after fruits:", fruits)

# tuple   /  buni qiymatini o'zagritib bo'lmaydi.   / biz qiymatni alohida olib ko'rishimiz mumkin.
animals = ("dog", "cat", "lion", "snake")
tuple_obj = ("helo", 100, True, None)

print("tuple animals:", animals[1])
animals[1] = "eagle"
# TypeError: 'tuple' object does not support item assignment
print("tuple animals:", animals[1])
