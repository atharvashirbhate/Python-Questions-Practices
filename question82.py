# Q82. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.


long_strings = lambda data: list(filter(lambda s: len(s) > 5, data))

words = input("Enter strings: ").split()
print(long_strings(words))






#output

#Enter strings: jay
#[]
#Enter strings: Atharva
#['Atharva']