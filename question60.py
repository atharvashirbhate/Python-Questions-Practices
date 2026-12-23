# Q60 Write a program which accepts one number and prints that many numbers in reverse order.


n = int(input("Enter a number: "))

for i in range(n, 0, -1):
    print(i, end=" ")
print()




#output
# Enter a number: 10
# 10 9 8 7 6 5 4 3 2 1
