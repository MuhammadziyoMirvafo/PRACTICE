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
