# Q75 Write a lambda function which accepts three numbers and returns largest number.


largest = lambda a, b, c: a if (a >= b and a >= c) else (b if b >= c else c)

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
z = int(input("Enter third number: "))
print(largest(x, y, z))




#output
#Enter first number: 10
#Enter second number: 12
#Enter third number: 10
#12
