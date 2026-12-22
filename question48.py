# Q48. Write a program which accepts one number and prints factorial of that number.


n = int(input("Enter a number: "))

if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    print(fact)




#output
# Enter a number: 5
# 120