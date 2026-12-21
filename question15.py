# Q15. What is the difference between print() and return? Explain with function example.


#Explanation:
# print() displays information on the screen.
# return sends a result back to the function caller, which can be stored in a variable.


def show():
    print("Hello Python")

def add():
    return 10 + 20

show()

result = add()
print("Addition:", result)



#output
#Hello Python
#Addition: 30