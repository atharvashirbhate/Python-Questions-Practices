# Q56. Write a program which accepts one character and checks whether it is vowel or consonant.


ch = input("Enter a character: ")

if len(ch) != 1 or not ch.isalpha():
    print("Please enter one alphabet")
elif ch.lower() in "aeiou":
    print("Vowel")
else:
    print("Consonant")



#output
# Enter a character: A
# Vowel

# Enter a character: d
# Consonant