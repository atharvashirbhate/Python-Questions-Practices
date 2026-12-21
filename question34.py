# Q34. Predict the output:


ba = bytearray([65, 66, 67])

ba[0] = 97

print(ba)




#Output:
#bytearray(b'aBC')




#Explanation:
#Initially, the bytearray contains A, B and C.
#ba[0] = 97 changes the first element from 65 to 97.
#97 represents the character 'a'.

#Why is this allowed?
#It is allowed because bytearray is mutable and its elements can be modified.