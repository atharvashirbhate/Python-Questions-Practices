# Q50. Write a program which accepts one number and prints all odd numbers till that number.



n = int(input("Enter a number: "))

for i in range(1, n + 1, 2):
    print(i, end=" ")
print()





#output
# Enter a number: 15
# 1 3 5 7 9 11 13 15