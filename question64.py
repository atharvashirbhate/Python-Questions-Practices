# Q64. Write a program which accepts one number and prints binary equivalent.


num = int(input("Enter a number: "))
n = abs(num)
binary = ""

while n > 0:
    binary = str(n % 2) + binary
    n = n // 2

if binary == "":
    binary = "0"
if num < 0:
    binary = "-" + binary
print(binary)



#output
# Enter a number: 20
# 10100