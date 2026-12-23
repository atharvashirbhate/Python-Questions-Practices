# Q55. Write a program which accepts one number and checks whether it is palindrome or not.


num = int(input("Enter a number: "))
n = num
rev = 0

while n > 0:
    rev = rev * 10 + n % 10
    n = n // 10

if rev == num:
    print("Palindrome")
else:
    print("Not Palindrome")



#output
#Enter a number: 23
#Not Palindrome

#Enter a number: 5
#Palindrome