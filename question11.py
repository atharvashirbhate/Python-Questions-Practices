# Q11. What is a user-defined function? Write a function to accept two numbers and return their multiplication.

#Explanation: The multiply() function accepts two numbers and returns their product using the return statement.
# A user-defined function is a function created by the programmer to perform a specific task. It helps in code reusability and reduces repetition.


def multiply(a, b):
    return a * b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = multiply(num1, num2)

print("Multiplication:", result)


#output
#Enter first number: 10
#Enter second number: 5
#Multiplication: 50