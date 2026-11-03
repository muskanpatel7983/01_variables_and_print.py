# User se dynamic input lena
name = input("What is your name: ")
age = input("What is your age: ")

# Input print karna
print(name)
print(age)
print("My name is", name, "and my age is", age)

# String to Integer conversion (Typecasting)
# input() hamesha text deta hai, calculation ke liye int() zaroori hai
age = int(age)
print("Age after 5 years:", age + 5)

# Variable reuse (DRY Principle)
name = "Muskan"
print(name, "is a good girl")
print(name, "practice every day")
