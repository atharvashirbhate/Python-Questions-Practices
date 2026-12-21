# Q21. What is the difference between List and Tuple in Python? Explain in terms of Mutability, Memory, Performance and Use cases.

# A List and Tuple are used to store multiple items in Python.

# Mutability: Lists are mutable, which means their elements can be changed. Tuples are immutable, which means their elements cannot be changed after creation.

# Memory: Lists generally consume more memory than tuples because they support modifications.

# Performance: Tuples are generally faster than lists for iteration and accessing elements.

# Use Cases: Lists are used when data needs to be modified, while tuples are used when data should remain unchanged.


my_list = [10, 20, 30]
my_tuple = (10, 20, 30)

my_list[0] = 100

print(my_list)
print(my_tuple)


#output
#[100, 20, 30]
#(10, 20, 30)