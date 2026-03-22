class Person:

    def __init__(self, name):
        self.name = name  # store name

    def talk(self):
        print(f"Hi, I am {self.name}. I am talking.")


# creating objects
shreeji = Person("shreeji sojitra")
shreeji.talk()

arya = Person("arya sojitra")
arya.talk()