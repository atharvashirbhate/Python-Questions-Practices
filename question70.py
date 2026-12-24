# Q70. Write a lambda function which accepts one number and returns True if number is even otherwise False.


is_even = lambda n: n % 2 == 0

num = int(input("Enter a number: "))
print(is_even(num))



#output
#Enter a number: 15
#False