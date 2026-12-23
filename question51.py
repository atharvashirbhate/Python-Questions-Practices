# Q51. Write a program which accepts one number and checks whether it is prime or not.


n = int(input("Enter a number: "))
is_prime = n > 1

for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break

if is_prime:
    print("Prime Number")
else:
    print("Not a Prime Number")




#output
# Enter a number: 10
# Not a Prime Number
