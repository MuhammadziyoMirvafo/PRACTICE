print("Hello Adam!")

message = "Python: everything is object"
print(message)

result = type(message)
print(result)


# Dunder __builtins__ , __init__

''' in Python, there are builtin tools:
1. TYPES >     int, float, str, list, dict
2. FUNCTION >  print() len() input() type() str()
3. CONSTANTS > true, false, none
'''

# pythonda ichki qurilgan toollarni ko'ramiz.

print(dir(__builtins__))
ad
