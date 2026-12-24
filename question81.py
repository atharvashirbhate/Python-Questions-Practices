# Q81. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.


from functools import reduce

minimum = lambda data: reduce(lambda a, b: a if a < b else b, data)

numbers = list(map(int, input("Enter numbers: ").split()))

if numbers:
    print(minimum(numbers))
else:
    print("List is empty") 


#output
#Enter numbers: 13 14 17 28 23
#13