'''
CLASS deep diving
(1) ENCAPSULATION
(2) INHERITENCE
(3) POLIMORPHISM
'''

print("===== inheritance====")


class Car():

    __description = "this class makes cars"
    print("class Car __private: ", __description)

    _info = "if it rains, I turn on the wiper"
    print("class Car protected: ", _info)

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def getDetails(self):
        print(f"this is {self.brand} {self.model}")

    def start(self):
        print(f"{self.model} starts engine")

    def stop(self):
        print(f'{self.model} stops engine')

    def maximizeSpeed(self):
        print('Maximal speed is not provided')


# ! PROTECTED encapsulation => parent va child class orasida sodir bo'ladi. (start misolida ko'ramiz). odatda ko'p foydalanilmaydi.

# child class

class Toyota(Car):

    # child parametrda parentda kelgan qiymatlar ham kiritladi
    def __init__(self, brand, model, category, speed):
        self.category = category
        self.speed = speed
        self.fuel = 0
        super().__init__(brand, model)

    def fillUpGasoline(self, a):
        self.fuel += a
        print(f"{self.model} got {self.fuel} liters")

    def maximizeSpeed(self):
        print(f"{self.model} {self.category} reaches {self.speed} km/h")


class Tesla(Car):
    def __init__(self, brand, model, category, speed):
        super().__init__(brand, model)
        self.category = category
        self.speed = speed
        self.battery = 0

    def chargePower(self, b):
        self.battery += b
        print(f"{self.model} charged {self.battery} %")

    def maximizeSpeed(self):
        print(f"{self.model} {self.category} reaches {self.speed} km/h")


my_car = Toyota('Toyota', 'Camry', 'sedan', 220)
my_car.start()
my_car.getDetails()
# my_car.start()
my_car.maximizeSpeed()
my_car.stop()
my_car.fillUpGasoline(20)

print("==== 2 ====")

your_car = Tesla('Tesla', 'Model S', 'sedan', 330)
your_car.start()
your_car.getDetails()
# your_car.start()

# ikkita bir xil nom bn berilyapti lekin boshqa boshqa operatsiyalar amalga oshdi. shu POLYMORPHISM deyiladi.
# Metod nomi bir xil (maximizeSpeed), lekin obyekt turiga qarab natija farq qiladi:
your_car.maximizeSpeed()
my_car.maximizeSpeed()

your_car.stop()
your_car.chargePower(50)

print(Car._info)
print(your_car._info)


print("==== polymorphism ====")

# Polymorphism: bir xil nom, har xil obyektda har xil ish.
#  Siz maximizeSpeed() deb chaqirasiz, har bir mashina o'zicha javob beradi.
# Instance (inglizcha: "nusxa", "namuna") = classdan yaratilgan aniq bir obyekt.

print(isinstance(my_car, Toyota))     # True   (o'z sinfi)
print(isinstance(my_car, Car))        # True   (parent)
print(isinstance(my_car, Tesla))      # False  (boshqa child)
print(isinstance(my_car, object))      # true
print(issubclass(Car, object))      # true


#  BU BOSHQA MISOL. BU OCHILSA BOSHQALAR ISHLAMAYDI
# class Car:
#     def maximizeSpeed(self):
#         print('Maximal speed is not provided')


# class Toyota(Car):
#     def maximizeSpeed(self):
#         print("Toyota is fast")


# garage = [Car(), Toyota(), "Bicycle"]

# for item in garage:
#     if isinstance(item, Car):
#         item.maximizeSpeed()
#     else:
#         print("Bu mashina emas:", item)
