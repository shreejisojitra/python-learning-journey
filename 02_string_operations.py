"""
String operations and slicing
"""

# string variable
course = "hi shreeji i miss you"

another = course[:]  # copy string

print(course)
print(course[9])     # print index
print(course[-8])    # negative index
print(course[0:6])   # index 0 to 6
print(course[:6])    # start to 6
print(course[3:6])   # index 3 to 6
print(course[3:])    # index 3 to end
print(course[:])     # full string
print(course[1:-1])  # remove first and last char

# string methods
course2 = "Python For Beginners"

print(len(course2))        # length of string
print(course2.upper())     # uppercase
print(course2.lower())     # lowercase
print(course2.find('P'))   # find index
print(course2.replace('P', 'K'))  # replace character
print('Python' in course2) # check word present or not

# string formatting
first = "shreeji"
last = "sojitra"

message = first + " [" + last + "] is a coder"  # normal concat
print(message)

msg = f"{first} [{last}] is a coder"  # f-string
print(msg)