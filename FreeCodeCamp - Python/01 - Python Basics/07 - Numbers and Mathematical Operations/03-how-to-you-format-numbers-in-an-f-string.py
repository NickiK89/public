# f"{value:.2f}" displays the value variable with 2 decimal places
# : introduces the format specifier
# .2 specficies 2 decimal places
# f formats the value as a floating-point number

value = 12.5
print(f"{value:.2f}") # Output 12.50
print(value) # Output 12.5

# Formatting longer numbers
value = 12.3456
print(f"{value:.2f}") # Output 12.35
print(value) # Output 12.3456

# Formatting with an F-String produces a String
value = 12.3456
display = f"{value:.2f}"
print(display) # Output 12.35
print(value) # Output 12.3456
print(type(display)) # Output <class 'str'>
print(type(value)) # Output <class 'float'>

# round()
value = 12.5
rounded_value = round(value, 2) # Round to max two decimal places
formatted_value = f"{value:.2f}" # Format to exaxtly two decimal places

print(rounded_value) # Output 12.5
print(formatted_value) # Output 12.50

# Approximation
total = 0.1 + 0.2
print(total) # Output 0.30000000000000004
print(f"{total:.2f}") # Output 0.30