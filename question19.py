# Q19. What is the difference between the following statements? Is this allowed? Why?

#answer
#Yes, this is allowed in Python.

#Python supports dynamic typing, so the same variable can store different data types at different times during program execution.
#- Initially, x stores an integer value 10.
#- Later, x stores a string value "Ten".
#- The latest assigned value is displayed.
#Reason: Python does not require a fixed data type declaration for variables.



x = 10
x = "Ten"

print(x)


#output
#Ten