# Q7. Why does the input() function always return a string? How can you convert it to another data type?




a = input("Enter a number: ")

print("Before conversion:", type(a))

b = int(a)

print("After conversion:", type(b))





#Output of this code:-
#Enter a number: 10
#Before conversion: <class 'str'>
#After conversion: <class 'int'>