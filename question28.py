# Q28. What is the range data type in Python? How is it different from a list of numbers?

# The range data type in Python represents an immutable sequence of numbers. It is commonly used in loops.

# Difference between Range and List:

# Range generates numbers when needed, whereas a list stores all its elements in memory.

# Range is immutable, whereas a list is mutable.

# Range generally uses less memory than a list containing the same sequence of numbers.


r = range(5)

print(r)
print(list(r))


#Output:

range(0, 5)
[0, 1, 2, 3, 4]