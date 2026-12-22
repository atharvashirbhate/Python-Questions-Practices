# Q47. Write a program which accepts one number and prints sum of first N natural numbers.


n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    total = total + i
print(total)





#output
#Enter a number: 5
#15