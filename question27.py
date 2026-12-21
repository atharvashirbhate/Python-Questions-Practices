# Q27. Predict the output:

d = {1: "One", 1: "ONE", 2: "Two"}

print(d)


#output 
# {1: 'ONE', 2: 'Two'}

#Explanation:

# Python dictionaries do not allow duplicate keys. When the same key appears again, its previous value is overwritten by the new value.

# Therefore, key 1 stores "ONE" instead of "One".