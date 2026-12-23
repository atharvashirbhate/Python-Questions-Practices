# Q57. Write a program which accepts one number and prints its factors.


n = int(input("Enter a number: "))

for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")
print()




#output
# Enter a number: 15
# 1 3 5 15
