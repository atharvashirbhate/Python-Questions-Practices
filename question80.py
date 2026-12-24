# Q80. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.


from functools import reduce

maximum = lambda data: reduce(lambda a, b: a if a > b else b, data)

numbers = list(map(int, input("Enter numbers: ").split()))

if numbers:
    print(maximum(numbers))
else:
    print("List is empty")


#output
#Enter numbers: 23 12 8 4
#23