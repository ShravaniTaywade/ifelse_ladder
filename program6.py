char = input("Enter a Charter :")

if len(char)!= 1:
    print("please enter exactly one character .")

elif char.isupper():
    print("Uppercase letter")

elif char.islower():
    print("Lowercase letter")

elif char.isdigit():
    print("Digit")

else:
    print("Special Character")
