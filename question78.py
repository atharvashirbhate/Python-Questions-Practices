# Q78. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.


odds = lambda data: list(filter(lambda n: n % 2 != 0, data))

numbers = list(map(int, input("Enter numbers: ").split()))
print(odds(numbers))





#output
#Enter numbers: 25
#[25]
