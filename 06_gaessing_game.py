# number guessing game

secret_number = 9
guess_count = 0
guess_limit = 3

# loop runs until guess limit is reached
while guess_count < guess_limit:
    guess = int(input("Guess the number: "))  # take user input
    guess_count += 1  # increase guess count

    if guess == secret_number:
        print("You guessed the number")
        print("You won!!!")
        break  # exit loop if correct guess

else:
    print("Sorry, you lost!!!")  # runs if loop ends without break