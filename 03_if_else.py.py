"""
Conditional statements (if-else)
"""

# example 1: basic if-elif-else
is_hot = False
is_cold = False

if is_hot:
    print("It's a hot day")
    print("It's really hot day")
elif is_cold:
    print("It's not a hot day")
    print("It's a cold day")
else:
    print("It's a lovely day")

print("Enjoy your day")


# example 2: price and down payment
price = 1000000
has_good_credit = True

if has_good_credit:
    down_payment = 0.2 * price  # 20% down payment

print(f"Down payment: ${down_payment}")


# example 3: logical operators (and, or, not)
has_high_income = True
has_criminal_record = True

# using AND + NOT
if has_high_income and not has_criminal_record:
    print("Eligible for loan")
else:
    print("Not eligible for loan")

# using OR
if has_high_income or has_criminal_record:
    print("Eligible for loan")
else:
    print("Not eligible for loan")


# example 4: temperature check
temp = 35

if temp > 35:
    print("It's a hot day")
else:
    print("It's a cold day")

# example 5: name validation
name = "shreeji"

if len(name) < 3:
    print("Name must be at least 3 characters")
elif len(name) > 50:
    print("Name must be a maximum of 50 characters")
else:
    print("Wow " + name + "... nice name!")