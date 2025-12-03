password = input("Enter your password: ")
hasupper = False
haslower = False
hasnumbers = False

for char in password:
    if char.isupper():
        hasupper = True
    elif char.islower():
        haslower = True
    elif char.isdigit():
        hasnumbers = True
if len(password) < 8:
    print("Password is weak. Password must be at least 8 characters long.")
elif hasupper and haslower and hasnumbers:
    print("Password is strong.")
elif hasupper and haslower:
    print("Password is weak. Add numbers to make password stronger")
else:
    print("Password is weak. Password must contain uppercase letters, lowercase letters and numbers.")