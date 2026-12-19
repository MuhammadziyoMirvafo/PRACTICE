'''
 OPERATORS & CONDITIONS
(1) Operators
(2) Condition
(3) Logical Operators
'''

print(" ===== Operators ===== ")
# + ->> =< <= */       is   // % += **

a = 19
b = 5

print("a>b :", a > b)     # true
print("a*b :", a * b)     # 95

print("a / b: ", a / b)
result = a // b     # bu butun son chiqarib beradi
left = a % b        # bu qoldqili bo'lish.
print(f"the result: {result} and left: {left}")

d = a + 100
# d += 100       # ikkisi bir xil natija
print("d:", d)

# **
print("b**2:", b**2)     # b ni kvadrati    b*b
print("b**3 :", b**3)    # b ni kubi        b*b*b

print("===== phyton qulayligi=====")

print("="*5)     # bu "=====" (ichida 5 ta = bor degani)

c = dict(name="Martin", age=35)
d = dict(name="Martin", age=35)
e = c

print("c == d", c == d)  # == only value
print(id(c), id(d), id(e))

print("c is d", c is d)  # is only reference
# bu yerda e > c ni referenceni olyapti va trure
print("c is e", c is e)


print(" ===== Operators ===== ")
