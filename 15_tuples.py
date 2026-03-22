# tuples are like lists but cannot be modified (immutable)

# immutable means we cannot change values after creation
numbers = (1, 2, 3, 6, 5, 6)

# tuple methods (only few available)
print(numbers.count(6))  # count occurrences of 6-->>here in tupple we have two '6'
print(numbers.index(2))  # find index of value

# accessing elements
print(numbers[0])  # first element
print(numbers[1])  # second element
print(numbers[2])  # third element

print(numbers)  # print full tuple