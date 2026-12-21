# Q20. Explain how Python manages memory automatically. Why does the programmer not need to explicitly allocate or free memory?
#Python manages memory automatically using a memory management system.
#1. Memory Allocation: Python automatically allocates memory when objects are created.
#2. Reference Counting: Python keeps track of how many references point to an object.
#4. Memory Management: Python manages memory without requiring the programmer to manually allocate or free it.
#Why is manual memory management not required?

#Python handles memory allocation and garbage collection automatically. Therefore, programmers can focus on writing code instead of managing memory manually.

a = [10, 20, 30]

b = a

print(a)
print(b)

del a

print(b)


#output
#[10, 20, 30]
#[10, 20, 30]
#[10, 20, 30]