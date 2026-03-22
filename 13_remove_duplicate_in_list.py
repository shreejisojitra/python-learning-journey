numbers = [2, 3, 2, 5, 6, 8, 3, 4, 6, 1]

# method 1: using set (removes duplicates but order may change)
unique_set = set(numbers)
print(unique_set)


# method 2: using loop (keeps original order)
unique = []

for number in numbers:
    if number not in unique:
        unique.append(number)

print(unique)