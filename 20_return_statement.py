# function with return value
def square(number):
    return number * number  # return square of number


result = square(3)
print(result)


# taking input from user
x = int(input("Number for square: "))  # convert string to int
print(square(x))


# function without return (returns None)
def square2(number):
    print(number * number)  # just prints value


print(square2(3))  # prints result and then None