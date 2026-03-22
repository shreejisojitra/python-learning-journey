# dictionary stores data in key-value pairs

# example:
# name : shreeji sojitra
# email: shreeji@gmail.com
# phone: 1234

# keys must be unique (no duplicate keys allowed)
# values can be any type (int, float, string, bool, etc.)

customer = {
    "name": "shreeji sojitra",
    "age": 19,
    "is_verified": True
}

# access values using keys
print(customer["name"])
print(customer["age"])
print(customer["is_verified"])

# accessing non-existing key using get()
print(customer.get("bod"))  # returns None if key not found
print(customer.get("bod", "jan 1 2007"))  # default value if key not found

# update existing value
customer["name"] = "shreeji"

# add new key-value pair
customer["bod"] = "jan 1 2007"

print(customer)