# Q23. Predict the output:

lst = [10, 20, 30]
tpl = (10, 20, 30)
 
lst[0] = 100
tpl[0] = 100

#output

# TypeError: 'tuple' object does not support item assignment



# Which line will raise an error and why?

#Explanation:

# lst[0] = 100 executes successfully because lists are mutable.

# tpl[0] = 100 raises a TypeError because tuples are immutable.