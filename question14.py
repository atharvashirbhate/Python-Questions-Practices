# Q14. Write a function that does not return anything but prints a message. Explain the default return value of such a function.

#Explanation:
# A function that does not explicitly return a value is called a non-returning function. It performs a task without returning a result.
# The function prints a message but does not use the return statement. By default, Python returns None when a function does not explicitly return a value.



def message():    
    print("Welcome to Python Programming")
    message()




#Output:
#Welcome to Python Programming