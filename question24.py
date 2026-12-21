# Q24 Explain why strings are immutable in Python.
# What happens internally when you modify a string variable?


# Strings are immutable in Python because their characters cannot be changed after the string is created.

# When we modify a string variable, Python creates a new string object instead of modifying the existing string.



s = "Hello"
s = s + " World"

print(s)


#output
# Hello World


# Explanation:

# Python creates a new string object containing "Hello World" and assigns it to the variable s. The original string remains unchanged.