import random  # for generating random numbers


class Dice:
    def roll(self):
        # generate two random numbers between 1 and 6
        first = random.randint(1, 6)
        second = random.randint(1, 6)

        return first, second  # return as tuple


# create object
dice = Dice()

# roll dice
print(dice.roll())
