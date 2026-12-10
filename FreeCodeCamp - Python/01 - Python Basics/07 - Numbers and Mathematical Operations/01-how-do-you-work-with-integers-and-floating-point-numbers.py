# Integers
my_int_1 = 56
my_int_2 = -4

print('my_int_1 type:', type(my_int_1))  # Output: <class 'int'>
print('my_int_2 type:', type(my_int_2))  # Output: <class 'int'>

# Addition
my_int_1 = 56
my_int_2 = 12
sum_ints = my_int_1 + my_int_2
print('Integer Addition:',sum_ints)  # Output: 68

# Subtraction
my_int_1 = 56
my_int_2 = 12

sum_ints = my_int_1 - my_int_2
print('Integer Subtraction:', sum_ints)

# Multiplication
my_int_1 = 12
my_int_2 = 4
product_ints = my_int_1 * my_int_2
print('Integer Multiplication:', product_ints)

# Division
my_int_1 = 56
my_int_2 = 12
div_ints = my_int_1 / my_int_2
print('Integer Division:', div_ints)

# Floating Point Numbers
my_float_1 = -12.0
my_float_2 = 4.9
print('my_float_1 type:', type(my_float_1))
print('my_float_2 type:', type(my_float_2))

# Addition with floats
my_float_1 = 5.4
my_float_2 = 12.0
float_addition = my_float_1 + my_float_2
print('Float addition:', float_addition)

# Subtraction with floats
my_float_1 = 5.4
my_float_2 = 12.0
float_subtraction = my_float_1 - my_float_2
print('Float subtraction:', float_subtraction)

# Multiplication with floats
my_float_1 = 5.4
my_float_2 = 12.0
float_multiplication = my_float_1 * my_float_2
print('Float multiplication:', float_multiplication)

# Division with floats
my_float_1 = 5.4
my_float_2 = 12.0
float_division = my_float_1 / my_float_2
print('Float division:', float_division)

# Mixing ints and floats
my_int = 56
my_float = 5.4
sum_int_and_float = my_int + my_float

# Complex arithmetic operations
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

mod_ints = my_int_1 % my_int_2
mod_floats = my_float_2 % my_float_1
print('Modulus of integers:', mod_ints) # Integer modulus: 8
print('Modulus of floats:', mod_floats) # Float modulus: 1.1999999999999993

# Floor division
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

floor_div_ints = my_int_1 // my_int_2

print('Floor division of integers:', floor_div_ints) # Floor division of integers: 4
print('Floor division of floats:', my_float_2 // my_float_1) # Floor division of floats: 2.0

my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

exp_ints = my_int_1 ** my_int_2
exp_floats = my_float_1 ** my_float_2
print('Integer Exponentiation:', exp_ints) # Integer Exponentiation: 951166013805414055936
print('Float Exponentiation:', exp_floats) # Float Exponentiation: 614787626.1765089

# Rounding errors happens because numbers are stored in a binary format, and some fractions cannot be represented exactly in binary.

# Converting data into integers or floats
# int --> float
my_int_1 = 56
my_float_1 = float(my_int_1)

print(my_float_1) # 56.0
print(type(my_float_1)) # <class 'float'>

# float --> int
my_float = 12.92563
my_int = int(my_float)

print(my_int)
print(type(my_int)) # <class 'int'>

# string --> int / float
my_str_int = '45'
my_str_float = '7.8'

converted_int = int(my_str_int)
converted_float = float(my_str_float)

print(converted_int, type(converted_int)) # 45 <class 'int'>
print(converted_float, type(converted_float)) # 7.8 <class 'float'>

# infinity
infinity = float('inf')
print(infinity) # inf
print(type(infinity)) # <class 'float'>

# round
my_int_1 = 4.798
my_int_2 = 4.253

rounded_int_1 = round(my_int_1)     # Round to zero decimal places
rounded_int_2 = round(my_int_2, 1)  # Round to one decimal place

print(rounded_int_1) # 5
print(rounded_int_2) # 4.3

# absolute value
num = -15
absolute_value = abs(num)
print(absolute_value) # 15

# pow raises a number to the power of another number
result_1 = pow(2, 3) # Equivalent to 2^3
print(result_1) # 8

result_2 = pow(2, 3, 5) # Equivalent to (2^3) % 5
print(result_2) # 3