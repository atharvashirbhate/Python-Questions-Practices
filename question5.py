#Q5. Predict the output.
#Explain why this happens.


#Explanation:
#Python generally reuses small integer objects. Therefore, both variables refer to the same object.



a = 10
b = 10

print(id(a) == id(b))





#Output of this code
#True