# Q79. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.


from functools import reduce

addition = lambda data: reduce(lambda a, b: a + b, data, 0)

numbers = list(map(int, input("Enter numbers: ").split()))
print(addition(numbers))



#output
#Enter numbers: 10 20 30
#60
