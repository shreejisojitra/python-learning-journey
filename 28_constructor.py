class Point:

    def __init__(self, x, y):
        self.x = x  # store x value in object
        self.y = y  # store y value in object

    def move(self):
        print("move")  # method to simulate movement

    def draw(self):
        print("draw")  # method to simulate drawing


# create object and pass values to constructor
point = Point(10, 20)

# access object attribute
print(point.x)