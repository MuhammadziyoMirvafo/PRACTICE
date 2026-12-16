'''Functions
1. Define & Call
2. Parametr & Argument
3. keyword & default argument
4. scope
'''

print("==== Define & Call ====")

# built in functions > type() print()
# function > resuable block of code.
# in JAVA - block {}, in python - uses identation. (bitta tab)

# DEFINE

# def greet(a):
#     pass             # funciton bo'sh bo'lsa "pass" yozib qo'yish kerak


def greet(a):
    print(f"hello {a}!")


def greeting(b):

    print("greeting ishladi")
    return f"whatsap {b}?"


# CALL
result = greet("Adam")
print(result)                   # bu void function. terminal > "none" chiqaradi

result2 = greeting("Adam")
print(result2)


print("==== keyword & default argument ====")


# shu yerda age ga default argument kiritib qo'ydik. callda age bermasa shu age chiqadi.
def give_greet(name, age=30):
    print("give_greet ishladi")
    return f"Hi {name}, your age is {age}"


# oxirgi argumentdan boshlab keyword argument qo'shish kerak. buni qo'yishdan maqsad tanishga oson bo'lishi uchun.
result3 = give_greet(name="Adam", age=25)
print(result3)

# bunda age argument yo'q, lekin terminalda 30 yosh deb chiqaradi.
result4 = give_greet(name="John")
print(result4)


print("==== scope ====")

b = 50

# def calculate(a, b):


# parametr va argumentda b qiytmat yo'q bo'lsa tashqaridan oladi.
def calculate(a):
    c = a + b
    print(f"value of c: {c}")


# agarda parametrda qiymat bermasdan argumentda qiymat kiritsa crash beradi.
calculate(3)
