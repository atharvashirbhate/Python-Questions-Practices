# Q37. What is the Boolean data type in Python? List all values that evaluate to False.

#Boolean is a built-in data type in Python that represents two values: True and False.

#The following values evaluate to False:
#False
#None
#0
#0.0
#0j
#Empty string ""
#Empty list []
#Empty tuple ()
#Empty dictionary {}
#Empty set set()
#Empty range range(0)

values = [False, None, 0, "", [], (), {}, set()]

for value in values:
    print(bool(value))


#Output:
#False
#False
#False
#False
#False
#False
#False
#False


#Explanation:
#The bool() function converts a value into its Boolean representation. Empty values and zero evaluate to False in Python.