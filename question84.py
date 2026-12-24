# Q84. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.


from functools import reduce

product = lambda data: reduce(lambda a, b: a * b, data, 1)

numbers = list(map(int, input("Enter numbers: ").split()))
print(product(numbers))




#output
#Enter numbers: 1 2 3 4 5
#120