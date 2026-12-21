# Q16. Write a program to display data type, memory address and size in bytes of a variable entered by the user.

import sys

value = input("Enter a value: ")

print("Data Type:", type(value))
print("Memory Address:", id(value))
print("Size in Bytes:", sys.getsizeof(value))


#output
#Enter a value: Python
#Data Type: <class 'str'>
#Memory Address: 140234567890
#Size in Bytes: 55