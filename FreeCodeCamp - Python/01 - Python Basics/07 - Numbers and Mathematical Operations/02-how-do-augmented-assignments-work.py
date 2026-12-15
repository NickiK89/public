# Basic syntax of augmented assignments
# variable += value is equivalent to variable = variable + value

my_var = 10
my_var += 5 
print(my_var) # Output: 15

# Same concept, but without augmented assignment
my_var = 10
my_var = my_var + 5
print(my_var) # Output: 15

# Subtraction
count = 14
count -= 3
print(count) # Output: 11

# Multiplication
product = 65
product *= 7
print(product) # Output: 455

# Division
price = 100
price /= 4
print(price) # Output: 25.0

# Floor division
total_pages = 23
total_pages //= 5
print(total_pages) # Output: 4

# Modulus
bits = 35
bits %= 2
print(bits) # Output: 1

# Exponentiation
power = 2
power **= 3
print(power) # Output: 8