import import_methods  # import full module

from import_methods import kg_to_lbs  # import specific function


# calling function directly
print(kg_to_lbs(100))

# calling function using module name
print(import_methods.kg_to_lbs(70))