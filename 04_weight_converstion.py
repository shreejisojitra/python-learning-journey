weight = float(input("Weight: "))  # take weight input

unit = input("(L)bs or (K)g: ")  # take unit

if unit.upper() == "L":
    converted = weight * 0.45  # lbs to kg
    print(f"Your weight is {converted} Kg")

elif unit.upper() == "K":
    print(f"Your weight is {weight} Kg")

else:
    print("Please enter valid input")