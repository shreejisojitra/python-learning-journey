# basic data types: numbers, booleans, strings
# complex types: lists, dictionaries
# we can define our own types using classes

# class contains data (attributes) and methods (functions)
class Point:  # class name should start with capital letter

    def move(self):
        print("move")

    def draw(self):
        print("draw")


# creating objects
point1 = Point()  # object of class
point1.move()
point1.draw()

point2 = Point()  # another object
point2.move()
point2.draw()

# adding attribute to object
point2.x = 546  # specific to this object
print(point2.x)