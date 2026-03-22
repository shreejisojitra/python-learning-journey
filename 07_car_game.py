# car game using while loop

command = ""
started = False

while True:
    command = input("> ").lower()  # take input and convert to lowercase

    if command == "start":
        if started:
            print("Car is already started!")
        else:
            print("Car started...")
            started = True

    elif command == "stop":
        if not started:
            print("Car is already stopped!")
        else:
            print("Car stopped...")
            started = False

    elif command == "help":
        print("""
start - start the car
stop  - stop the car
quit  - exit the game
""")

    elif command == "quit":
        print("Oops! You exited the game.")
        break

    else:
        print("Sorry, I don't understand that command.")