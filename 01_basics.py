"""
Basic Python
"""


# print output on screen
print("Hello, World!")
print("*" * 10)  # print * 10 times

# variables (store values)
price = 13        # integer
rating = 4.9      # float
name = "shreeji"  # string
is_published = True  # boolean

print(price)       # print variable value
print(rating)
print(name)
print(is_published)

# input from user
name_f = input("What is your name? ")  # take input
print("Hi " + name_f)  # combine strings

color_fav = input("What is your favorite color? ")
print(name_f + " likes " + color_fav)

# type conversion (string → int)
birth_year = input("Enter your birth year: ")
age = 2026 - int(birth_year)  # convert to int
print("Your age is " + str(age))  # convert to string

# weight conversion
weight_lbs = input("Enter weight (lbs): ")
weight_kgs = int(weight_lbs) * 0.45
print("Weight in kg: " + str(weight_kgs))

# arithmetic operations
print(10 + 3)   # addition
print(10 - 3)   # subtraction
print(10 * 3)   # multiplication
print(10 / 3)   # division
print(10 // 3)  # floor division
print(10 % 3)   # remainder
print(10 ** 3)  # power

# math functions
import math  # math module use for math functions
y = 2.9
print(round(y))        # round value
print(abs(-7.25))     # absolute value
print(math.ceil(y))   # round up
print(math.floor(y))  # round down