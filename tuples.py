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
# animals[1] = "eagle"
# TypeError: 'tuple' object does not support item assignment
print("tuple animals:", animals[1])

print(" ==== argumentlarni yoyish ===== ")
# try avoid these
people = "Andrew", "John"
animals = "dog",
# ///////////////////// quyida tuple amallar ////////////////////////////

# groups = ["MIT", "FLEX", "A11", "Team B"]
# (a, b, c, d) = groups
# print(f"a: {a} and d: {d}")         # xarflarga guruh nomlari ko'chdi

groups = ["MIT", "FLEX", "A11", "Team B", "FLY"]
# *c manosi > a va b dan keyin keladigan barcha qiymatlar c ga jamlanadi.
(a, b, *c) = groups
print(f"a: {a} and d: {c}")    # natija: a: MIT and d: ['A11', 'Team B', 'FLY']


# *args > tuple       // biz nechta argument borligi bilmagan xollarda parametrga *args bergan xolda tuple qilishimiz mumkin.
# bu iterate qiladi va barcha argumentlar hisoblanguncha ishlaydi
def calculate(*args):
    print("*args >", args)
    total = 1
    for x in args:
        total *= x
    print(f"the total value: {total}")
    return total


# CALL
calculate(1, 3, 2, 5)
print(" ----- ")
calculate(0, 2, 300)
print(" ----- ")
calculate(5, 7)


print(" ---=========-- ")
# ** kwargs > dictionary     / berilayotgan argumentlar miqdori noaniq bo'lganda shu mantiqlardan foydalanamiz


def introduce(** kwargs):     # kwargs > key word arguments / ya'ni argumentda keylar bilan kelgan
    print(f"the type(**kwargs) value: {type(kwargs)}")
    print(f"Hi, I am {kwargs["name"]} and I am {kwargs["age"]} years old!")


# CALL
introduce(name="Justin", age=28)
introduce(name="Olma", age=20012)

print(" ---=========-- ")


def greeting(*args, ** kwargs):
    print("*args >", args)
    print(" ** kwargs >", kwargs)


# CALL
greeting("hi", True, 10, name="John", age=22)


print(" ==== ZIP  ===== ")
# zip() ikki to'plamni bir xil o'rindagi elementlari bo'yicha juftlab bog'laydi va qisqasi tugagan joyda to'xtaydi.
tuple1 = (1, 2, 3, 4)
tuple2 = ('a', 'b', 'c')

zipped = zip(tuple1, tuple2)
print("zipped:", zipped)   # bunday xolada zipni ichidagi malumot chiqmaydi
result = list(zipped)      # zip ni list orqali ochamiz
print(f"the result: {result}")
