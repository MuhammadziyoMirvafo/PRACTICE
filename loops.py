'''
LOOP operators
(1) for
(2) break/else
(3) while
'''

import random
print("======= FOR OPERATOR =======")
# Iterable objects > string dict tuple list range map filter

text = "MIT"
numbs = [10, 7, 3, 4]
car_obj = dict(brand="Ferrari", year=2025)
range_obj = range(5)

for letter in text:
    print(f"the letter: {letter}")

print(" ----- ")

for number in numbs:
    print(f"the number: {number}")

print(" ----- ")
for x in range_obj:
    print(f"the element:, {x}")

print(" ----- ")
for key in car_obj:
    print("car_obj's key:", key)

print(" ----- ")
# range 19 gacha davom etadi ekan..(20 dan katta raqam olmayd) o'rtada ebrilgan qiymatgacha hisoblaydi
for x in range(1, 10, 1):
    print(f"x: {x}")

print("======= break/else =======")

# takrorlanish qiymati aniq bo'lganda FOR

for x in range(1, 20, 6):
    print(f"x: {x}")
    if x > 10:
        print("Reached break")
        break
    else:
        print("executed successfully")

print("======= while operator =======")  # takrorlanish qiymati aniq emas

number = 40
while number > 0:
    number -= 10
    print("result:", number)

# //////////////////////////


number = random.randint(1, 100)
attempt = 0

print("Men 1 dan 100 gacha son o'yladim. Toping!")

while True:           # js, C tillarda (do whle)
    attempt += 1
    guess = int(input("Sonni toping: "))

    if guess > number:
        print("Siz tanlagandan kichikroq")
    elif guess < number:
        print("Siz tanlagandan kattaroq")
    else:
        print(f"Topdingiz! Son {number} edi. Urinishlar soni: {attempt}")
        break
# break bo'lishi shart. aks xolda sintax to'xtamaydi
