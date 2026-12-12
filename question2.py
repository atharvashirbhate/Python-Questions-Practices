# 2. What is the difference between:
#a = 10
#b = 10
#and 
#a = [10]
#b = [10]
#Explain using id().



# Example 1
a = 10
b = 10

print(id(a) == id(b))

# Example 2
a = [10]
b = [10]

print(id(a) == id(b))




#Output of this code:-
#True
#False

