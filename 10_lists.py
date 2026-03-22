# basic list
names = ['shreeji', 'arya', 'aryan', 'anila', 'gopal']

print(names[2:4])  # print elements from index 2 to 3
print(names)       # print full list

# update value
names[2] = 'aryan1'
print(names)       # updated list


# example 2: loop through list
for name in names:
    print(name)  # print each name


# example 3: check item in list
if 'arya' in names:
    print("arya is present in list")
else:
    print("arya not found")