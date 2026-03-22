# example 1: import full module from package
from ecommerce import shipping

print("----Example 1----")
shipping.calc_shipping()  # call using module name


# example 2: import specific function
from ecommerce.shipping import calc_shipping

print("----Example 2----")
calc_shipping()  # call directly


# example 3: full path import
import ecommerce.shipping

print("----Example 3----")
ecommerce.shipping.calc_shipping()  # call using full path