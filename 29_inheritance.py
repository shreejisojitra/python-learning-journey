# Mammal class is parent class of Dog and Cat
class Mammal:
    def walk(self):  # this function will be used by child classes
        print("walk")


# Dog class is child class (inherits from Mammal)
class Dog(Mammal):
    # here Dog automatically gets walk() from Mammal
    # no need to write again
    pass  # class cannot be empty, so we use pass


# Cat class is also child class
class Cat(Mammal):
    # same as Dog, Cat also uses walk() from Mammal
    pass  # no extra code needed


# creating objects
dog = Dog()
dog.walk()  # calling inherited function

cat = Cat()
cat.walk()  # calling inherited function