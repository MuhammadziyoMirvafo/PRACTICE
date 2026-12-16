# print("========== numbers ============")

# '''
# in JAVA, variable is a name of storage location.
# in Python, variable is a named reference.
# '''

# count = 100
# count_type = type(count)
# # print("COUNT:", count, count_type)

# # format sting => f
# print(f"the count: {count} and type: {count_type}")

# result1 = count.bit_count()  # method
# result2 = count.numerator    # state
# print(result1, result2)


# print("========== string ============")

# course = "AI Python fullstack"
# result = type(course)
# print(f"type of course: {result}")

# # title methodni vazifasi tanlangan qaotrni har bir so'zini birinchi harfi katta qolganini kichik harfda olib beradi.
# result = course.title()
# print(f"title's result: {result}")

# result = course.upper()             # barcha harflar katta
# print(f"upper's result: {result}")

# result = course.replace("fullstack", "masterclass")
# print(f"replace's result: {result}")
# print(course)


# print("========== boolean ============")
# # functions > type() input() bool() int() str()

y = input("give your value for y: ")     # y ga value terminalda qo'shiladi
print("result of y:", y)

result = y.isnumeric()
# value terminalda beriladi va "true" yoki "false" natija ham terminalda chiqadi / raqam kiritilmasa false.
print(f"the input value is numeric: {result}")

# TRUTHY VS FALSY value
# TRUTHY > truthy: True, 100, -20, "olma"
# FALSY > falsy:   False, 0, "", None

# test_falsy = ""
# print("the FALSY:", bool(test_falsy))

# # or deb boshqa qiymatlar qo'shilishi mumkin va bitta truthy bo'lsa ham true chiqadi.
# test_falsy = "9"
# print("the FALSY:", bool(test_falsy))

# test_truthy = "olma"
# print("the TRUTHY:", bool(test_truthy))
