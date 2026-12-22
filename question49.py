# Q49. Write a program which accepts one number and prints all even numbers till that number.


n = int(input("Enter a number: "))

for i in range(2, n + 1, 2):
    print(i, end=" ")
print()




#output
# Enter a number: 15
# 2 4 6 8 10 12 14