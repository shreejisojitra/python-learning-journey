import random  # built-in module for generating random values

# generate random numbers
for i in range(3):
    print(random.random())        # random float between 0 and 1
    print(random.randint(10, 20)) # random integer between 10 and 20


# select random item from list
members = ['shreeji', 'arya', 'aryan', 'yashvi']

leader = random.choice(members)
print(leader)