# keyword arguments in functions

# position matters in normal arguments,
# but keyword arguments allow passing values by name

def function_with_parameters(f_name, l_name):  # parameters receive values
    print(f"Hello {f_name} {l_name}!")
    print("Welcome to home")


print("start here")

# using keyword arguments (order does not matter)
function_with_parameters(l_name="sojitra", f_name="shreeji")#here give all value key otherwise give error

# using positional arguments (order matters)
function_with_parameters("arya", "sojitra")

print("end here")


