# Q58. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Division by zero is not possible")




#output
#Enter first number: 155
#Enter second number: 15
#Addition: 170
#Subtraction: 140
#Multiplication: 2325
#Division: 10.333333333333334