#6. Write a program that accepts two numbers from user and prints their:
#1) Addition
#2) Subtraction
#3) Multiplication
#4) Division


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Division is not possible")


#Output of this code:- 

#Enter first number: 10
#Enter second number: 5
#Addition: 15.0
#Subtraction: 5.0
#Multiplication: 50.0
#Division: 2.0
