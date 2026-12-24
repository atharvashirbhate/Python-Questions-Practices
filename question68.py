# Q68. Write a lambda function which accepts two numbers and returns maximum number.


maximum = lambda a, b: a if a > b else b

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print(maximum(x, y))



#output
#Enter first number: 12
#Enter second number: 25
#25