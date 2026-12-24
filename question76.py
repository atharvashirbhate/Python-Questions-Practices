# Q76 Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.


squares = lambda data: list(map(lambda n: n * n, data))

numbers = list(map(int, input("Enter numbers: ").split()))
print(squares(numbers))





#output
#Enter numbers: 15
#[225]

