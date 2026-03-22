# example 1: loop through list
for item in ['shreeji', 'aryan', 'arya']:
    print(item)  # print each item


# example 2: range function
for item in range(5, 10, 2):
    print(item)  # print numbers with step 2


# example 3: sum of list
prices = [10, 20, 30, 40]
total = 0

for price in prices:
    print(price)     # print each price
    total += price   # add to total

print(f"total {total}")  # print final sum