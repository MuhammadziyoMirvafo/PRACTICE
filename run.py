# print("Hello Adam!")

# message = "Python: everything is object"
# print(message)

# result = type(message)
# print(result)


# # Dunder __builtins__ , __init__

# ''' in Python, there are builtin tools:
# 1. TYPES >     int, float, str, list, dict
# 2. FUNCTION >  print() len() input() type() str()
# 3. CONSTANTS > true, false, none
# '''

# # # pythonda ichki qurilgan toollarni ko'ramiz.

# print(dir(__builtins__))


# O'YIN

import random

number = random.randint(1, 100)
urinish = 0

print("Men 1 dan 100 gacha son o'yladim. Toping!")

while True:
    try:
        guess = int(input("Sonni toping: "))
    except ValueError:
        print("Iltimos, son kiriting!")
        continue

    urinish += 1

    if guess > number:
        print("Kichikroq")
    elif guess < number:
        print("Kattaroq")
    else:
        print(f"Topdingiz! Son {number} edi. Urinishlar soni: {urinish}")
        break
