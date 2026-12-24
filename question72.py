# Q72. Write a lambda function which accepts one number and returns True if divisible by 5.


divisible_by_5 = lambda n: n % 5 == 0

num = int(input("Enter a number: "))
print(divisible_by_5(num))




#output
#Enter a number: 5
#True

#Enter a number: 4
#False
