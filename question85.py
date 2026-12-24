# Q85. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.


count_even = lambda data: len(list(filter(lambda n: n % 2 == 0, data)))

numbers = list(map(int, input("Enter numbers: ").split()))
print(count_even(numbers))





#output
## Output
# Enter numbers: 10 15 20 25 30
# 3

#Output 3 isliye aaya kyunki list mein teen even numbers hain: 10, 20 aur 30.