# Q35. What is None in Python? Is it the same as 0, False, or empty string?

# None is a special value in Python that represents the absence of a value or no value.
# It is not the same as 0, False or an empty string.
# None represents no value.
# 0 is an integer.
# False is a Boolean value.
# "" is an empty string.

#Explanation:
# All these values have different data types, even though they are considered false in a Boolean context.

a = None
b = 0
c = False
d = ""

print(type(a))
print(type(b))
print(type(c))
print(type(d))


#Output:
#<class 'NoneType'>
#<class 'int'>
#<class 'bool'>
#<class 'str'>