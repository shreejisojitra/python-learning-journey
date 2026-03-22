numbers = [1, 2, 5, 16, 15, 4]

max_number = numbers[0]  # assume first element is largest

for number in numbers:
    if number > max_number:
        max_number = number  # update if bigger number found

print(max_number)