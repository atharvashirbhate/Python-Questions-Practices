# Q26. What is a dictionary in Python? Explain Key-value pair, Why keys must be immutable and Why duplicate keys are not allowed.

# A dictionary is a built-in data type in Python that stores data in key-value pairs.

# 1. Key-value Pair:

# Each item in a dictionary contains a key and its corresponding value.

# 2. Why keys must be immutable:

# Dictionary keys must be hashable so that Python can locate values efficiently. Immutable types such as strings, numbers and tuples (containing hashable elements) can be used as keys.

# 3. Why duplicate keys are not allowed:

# Dictionary keys must be unique. If the same key is used again, its previous value is replaced by the new value.

student = {
    "name": "Atharva",
    "age": 22,
    "course": "MCA"
}

print(student)
print(student["name"])

#output
# {'name': 'Atharva', 'age': 22, 'course': 'MCA'}
# Atharva