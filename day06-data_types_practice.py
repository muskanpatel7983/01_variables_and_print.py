
# Day 2 - Python Practice
# Date: 3 December 2026

# 1. Integer and String

a = 5
b = "5"

print(a + a)  # 10
print(b + b)  # 55


# 2. String Repetition

print("Hi" * 3)  # HiHiHi


# 3. Type Conversion using int()

x = "10"
y = int(x)

print(y + 5)  # 15


# 4. Type Conversion using float()

price = "10.5"
new_price = float(price)

print(new_price + 10)  # 20.5


# 5. int() with float

a = 12.9
b = int(a)

print(b)  # 12


# 6. round() Function

print(round(12.9))  # 13
print(round(15.3))  # 15
print(round(15.8))  # 16


# 7. Converting String to Float and then Integer

a = "20.8"

b = float(a)
c = int(b)

print(c)  # 20


# 8. Examples of Different Errors

# int("15.5") causes ValueError
# int("hello") causes ValueError

# "10" + 5 causes TypeError
