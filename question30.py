# Q30. What is the difference between range(1, 10) and range(1, 10, 2)? Explain the parameters.

#The range() function generates a sequence of numbers using start, stop and step parameters.

#1. range(1, 10):

#Start = 1
#Stop = 10
#Step = 1 (default)

#It generates numbers from 1 to 9.

#2. range(1, 10, 2):

#Start = 1
#Stop = 10
#Step = 2

#It generates numbers from 1 to 9 with a difference of 2.

print(list(range(1, 10)))
print(list(range(1, 10, 2)))

# Output:
#[1, 2, 3, 4, 5, 6, 7, 8, 9]
#[1, 3, 5, 7, 9]

#Explanation:
#Start: Specifies the starting number.
#Stop: Specifies the ending limit (excluded).
#Step: Specifies the difference between consecutive numbers.