# Q63. Write a program which accepts one number and checks whether it is perfect number or not.


n = int(input("Enter a number: "))
total = 0

for i in range(1, n):
    if n % i == 0:
        total = total + i

if n > 0 and total == n:
    print("Perfect Number")
else:
    print("Not a Perfect Number")





#output
# Enter a number: 15
# Not a Perfect Number

# Enter a number: 6
# Perfect Number