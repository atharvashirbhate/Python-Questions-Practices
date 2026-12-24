# Q83. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.


divisible = lambda data: list(filter(lambda n: n % 3 == 0 and n % 5 == 0, data))

numbers = list(map(int, input("Enter numbers: ").split()))
print(divisible(numbers))





#output
#Enter numbers: 10 15 25 30 35 40 45
#[15, 30, 45]