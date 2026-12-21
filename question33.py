# Q33. What is the difference between bytes and bytearray? Mention mutability and use cases.

# Both bytes and bytearray are used to store binary data in Python.

# 1. Bytes:
#Bytes are immutable.
#Their values cannot be modified after creation.
#Used when binary data should remain unchanged.

#2. Bytearray:
#Bytearray is mutable.
#Its values can be modified after creation.
#Used when binary data needs to be changed.


b = bytes([65, 66, 67])
ba = bytearray([65, 66, 67])

print(b)
print(ba)


#Output:

#b'ABC'
#bytearray(b'ABC')