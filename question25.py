# Q25. Predict the output:


s = "Python"
print(id(s))

s = s + "3"
print(id(s))


#output
#2139899841776
#2139900430784


#Explanation:

#id() returns the identity of an object.

#Initially, s refers to the string "Python".

#After concatenation, Python creates a new string object "Python3".

#Therefore, the identity generally changes.

#Reason: Strings are immutable in Python

