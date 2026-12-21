# Q13. Predict the output and explain the reason.

#Explanation:
# The function fun() creates a local variable x = 10.
# The first print(x) displays 10 because x is accessible inside the function.
# The second print(x) gives a NameError because x is a local variable and cannot be accessed outside the function.


def fun():
    x = 10
    print(x)

fun()
#print(x)   #Error



#output 
#10
#NameError: name 'x' is not defined