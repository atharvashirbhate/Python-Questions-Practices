# Q52. Write a program which accepts one number and prints count of digits in that number.


n = abs(int(input("Enter a number: ")))
count = 1

while n >= 10:
    n = n // 10
    count = count + 1
print(count)





#output
# Enter a number: 10
# 2