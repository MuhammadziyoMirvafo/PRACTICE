
'''Paradigm > OOP and Functional programming
OOP > 4 concepts > Abstraction, encapsulation, inheritance, polimorphism

CLASS deep diving
(1) ENCAPSULATION
(2) INHERITENCE
(3) POLIMORPHISM

'''

print(" ===== ENCAPSULATION====")
# encapsulation:  piblic  _protected  __private


class Account():
    # state
    description = "this class makes accounts"

    # constructor
    def __init__(self, owner, amount, currency="usd"):
        self.__owner = owner
        self.__amount = amount
        self.currency = currency

    # method
    def show_balance(self):
        print(f"Hi {self.__owner}, you have {self.__amount} {self.currency}")

    def deposit(self, miqdor):
        print("deposited:", miqdor)
        self.__amount += miqdor

    def withdraw(self, miqdor):
        print("withdrawed:", miqdor)
        self.__amount -= miqdor

    @property
    def window(self):
        return self.__owner

    @window.setter
    def window(self, new_owner):
        print("window.setter result:", new_owner)
        self.__owner = new_owner


'''
Muhim qoidalar:
Ikkala metod bir xil nomda bo'lishi kerak (window).
Setter dekoratori getter nomiga bog'liq: @window.setter.
Avval @property (getter) yoziladi, keyin setter.
Private atribut nomi (__owner) va property nomi (window) har xil bo'ladi.
biz private __ownerni tashqaridan ko'rish va o'zgaritirsh imkoni yo'q. dekoratorlar seyf derazasi vazifasini bajaradi.
shular orqali private malumotlar olinadi.
'''


go = Account.description
print(go)

my_account = Account("Bob", 1000, currency="krw")
my_account2 = Account("Dani", 5900)
my_account.show_balance()
my_account2.show_balance()


print(" ---=====--- ")
my_account.deposit(1000)
my_account.withdraw(500)
my_account.show_balance()

print(" ---=== why we need private ==--- ")

my_account.amount = 203000
my_account.owner = "Kim"
my_account.show_balance()

print(" ---=== checking __private ==--- ")

try:
    # result = my_account.__amount
    # agar ownerdagi private ni olib tashlasam result kim chiqadi. chunki bitta tepada amount (private yoq) yaratib qo'yganman. bu classga aloqasi yo'q yangi amount.
    result = my_account.__owner
    print("checking result:", result)
except Exception as err:
    print("no target state found:", err)

print(" ---=== dekorator ==--- ")

print("__owner:", my_account.window)
my_account.window = "Adam"
print("new owner:", my_account.window)
