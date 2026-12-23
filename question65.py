# Q65. Write a program which accepts marks and displays grade.


marks = float(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 75:
    print("Distinction")
elif marks >= 60:
    print("First Class")
elif marks >= 50:
    print("Second Class")
else:
    print("Fail")



#output
# Enter marks: 45
# Fail

# Enter marks: 85
# Distinction