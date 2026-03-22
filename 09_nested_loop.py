# example 1: nested loop
for x in range(2):
    print("xxxxx")  # outer loop
    for y in range(x + 1):
        print("XX")  # inner loop

print("_________new________")


# example 2: simple pattern using list
numbers = [5, 2, 5, 2, 2]

for x in numbers:
    print("x" * x)  # print pattern using multiplication

print("_________new________")


# example 3: pattern using nested loop
for x_count in numbers:
    output = ""

    for count in range(x_count):
        output += "x"  # build string step by step

    print(output)