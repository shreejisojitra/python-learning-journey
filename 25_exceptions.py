# handling errors using try-except

# example 1: handle invalid input
try:
    age = int(input("age: "))  # convert input to integer
    print(age)

except ValueError:  # catches invalid input (if letters so catches)
    print("Invalid value")


# example 2: multiple exceptions
try:
    age = int(input("age: "))
    income = 2000
    risk = income / age  # may cause division by zero

    print(age)

except ValueError:  # catches invalid input
    print("Invalid value")

except ZeroDivisionError:  # catches division by zero
    print("Age cannot be zero")