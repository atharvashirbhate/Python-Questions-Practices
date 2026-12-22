# Q42. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.


def ChkGreater(a, b):
    if a > b:
        print(a, "is greater")
    elif b > a:
        print(b, "is greater")
    else:
        print("Both numbers are equal")

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
ChkGreater(x, y)



#output
# Enter first number: 12
# Enter second number: 8
# 12 is greater