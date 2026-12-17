'''CLASS
1. what is class
2. ordinary & static class
3. special methods
'''

print("==== what is class ====")
# class > blueprint for object cration
# structure > state constructor method


class Person():
    # state
    message = "static state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"Hi, my name is {self.name} and I'm {self.age}.")

    # static method
    @classmethod
    def explain(cls):                              # (cls) bu documentationga ko'ra yozilishi shart
        print("this is static method and executed")


person1 = Person("Adam", 25)
person2 = Person("Justin", 50)

# stateni call (ordinary)
print("person1.name:", person1.name)

# methodni call  (ordinary)
person1.introduce()
person2.introduce()

# static state call
new_message = Person.message
print("new_message:", new_message)

# static method call
Person.explain()


print("==== special methods ====")
# Python's most common speacial methods:
# __init__ __new__ __str__ __call__ __getitem__ __len__


class Car():
    description = "this class makes cars"

    # bu sintax ni (yani new) yozish shart emas, u avtomatok xosil bo'ladi.
    def __new__(cls, *args):               # class dan bohsqa argumentlar ham oladi
        print("Dunder new is executed")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    def start_engine(self):
        print(f"{self.name} started engine")

    def stop_engine(self):
        print(f"{self.name} stopped engine")

    def give_info(self):
        print(f"this is {self.name} and it was manufactured in {self.year}.")

    # bu sintaxdan maqsad, classdan yaratilgan objectni o'zini print qilganda stringda malumot uzatadi.
    def __str__(self):
        return f"{self.name} was manufactured in {self.year}"

    # quyidagi method classdan yaratilgan objectni method kabi chaqirganda ishlatadi
    def __call__(self):
        print("object called as method")
        print(f"Hi, I'm {self.name} and manufactured in {self.year}")

        # return bilan qiymatini ham olsa bo'ladi ekan. buni (retun_check) bilan sinab ko'rdim
        return f"Hi, I'm {self.name} and manufactured in {self.year}"


my_car = Car("Spark", 2025)

my_car.start_engine()
# my_car.give_info()
print(my_car)

print("-------------------")
your_car = Car("K5", 2026)
your_car.stop_engine()

# quyidagi xolatda __str__ foydalanmasa (<__main__.Car object at 0x000) shu natijani chiqaradi
print(your_car)

# your_car objectni method kabi chaqirganda ishlashini ko'ramiz
your_car()
my_car()

# qiymat qaytarishini tekshirish uchun.
return_check = my_car()
print("return_check:", return_check)
