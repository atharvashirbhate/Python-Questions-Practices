# Q77. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.


evens = lambda data: list(filter(lambda n: n % 2 == 0, data))

numbers = list(map(int, input("Enter numbers: ").split()))
print(evens(numbers))




#output
#Enter numbers: 20
#[20]