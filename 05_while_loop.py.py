"""
While loop
"""

# example 1: star pattern
i = 1  # starting value

# loop runs until condition becomes false
while i <= 5:
    print("*" * i)  # print pattern of stars
    i = i + 1       # increment value

print("Done")  # loop finished


# example 2: counting numbers
count = 1  # starting value

while count <= 5:
    print(count)   # print numbers from 1 to 5
    count += 1     # increment value