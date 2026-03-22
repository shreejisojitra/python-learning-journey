numbers = [5, 2, 6, 1, 7]

numbers.append(20)  # add element at end
print(numbers)

numbers.pop()  # remove last element
print(numbers)

print(numbers.index(5))  # find index of value

numbers.remove(1)  # remove specific value
print(numbers)

numbers.insert(2, 3)  # insert 3 at index 2
print(numbers)

numbers.sort()  # sort list
print(numbers)

numbers.reverse()  # reverse list
print(numbers)

print(numbers.count(2))  # count occurrences of 2

print(50 in numbers)  # check if value exists

print(len(numbers))  # length of list

numbers2 = numbers.copy()  # copy list
print(f"numbers2 from numbers: {numbers2}")

numbers.clear()  # remove all elements
print(numbers)

print(numbers2)  # copied list remains unchanged