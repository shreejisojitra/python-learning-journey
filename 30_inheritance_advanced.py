# parent class
class Mammal:
    def walk(self):  # common function for all
        print("walk")


# Dog class (child of Mammal)
class Dog(Mammal):
    def bark(self):  # this function only for Dog
        print("bhav bhav bhavvvv....")


# Cat class (child of Mammal)
class Cat(Mammal):
    def meow(self):  # this function only for Cat
        print("meowww....")


print("________Dog________")
dog = Dog()
dog.walk()  # from parent class
dog.bark()  # from Dog class

print("________Cat________")
cat = Cat()
cat.walk()   # from parent class
cat.meow()   # from Cat class