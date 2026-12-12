# 3. What does the id() function return?
# Is the value returned by id() same for two variables holding the same value?



a = 10
b = 10

print(id(a))
print(id(b))
print(id(a) == id(b))






#Output of this code:-
#140722930820296
#140722930820296
#True
