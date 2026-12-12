# 4. What is the purpose of getsizeof()?
# Why is memory size different for different data types?



import sys

a = 10
b = "Hello"
c = [10, 20, 30]

print("Integer:", sys.getsizeof(a))
print("String:", sys.getsizeof(b))
print("List:", sys.getsizeof(c))






#Output of this code:-
#Integer: 28
#String: 46
#List: 88



