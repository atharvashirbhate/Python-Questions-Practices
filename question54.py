# Q54. Write a program which accepts one number and prints reverse of that number.


num = int(input("Enter a number: "))
n = abs(num)
rev = 0

while n > 0:
    rev = rev * 10 + n % 10
    n = n // 10

if num < 0:
    rev = -rev
print(rev)




#output
# Enter a number: 12345
# 54321
