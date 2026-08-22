from datetime import datetime


print("Hello World")

# Scalar variables - Store Single Value
name = "Arumugaraj"
age = 30
height = 5.9
is_student = False

#Displaying the values and type of the scalar variables
print("Name:", name, "Type:", type(name))
print("Age:", age, "Type:", type(age))
print("Height:", height, "Type:", type(height))
print("Is Student:", is_student, "Type:", type(is_student))

#type conversion
age = "56"
print("Age:", age, "Type:", type(age))
age_int = int(age)
print("Age after conversion:", age_int, "Type:", type(age_int))

# simple if condition
newage = input("Enter your age: ")

if int(newage) > 18:
    print("You are an adult.")
    print(f"{name}, with {height} you are eligible to vote. {datetime.now()}")
elif int(newage) == 18:
    print("You are exactly 18 years old.")
else:
    print("You are a minor.")