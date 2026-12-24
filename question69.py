# Q69. Write a lambda function which accepts two numbers and returns minimum number.


minimum = lambda a, b: a if a < b else b

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print(minimum(x, y))




#output
#Enter first number: 10
#Enter second number: 5
#5
