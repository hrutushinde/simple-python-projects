import random
import string

print("__PASSWORD GENERATOR__")
length = int(input("Enter the length of the password : "))
if length < 4:
    print("Password must be at least 4.")
else:
    charact = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password+= random.choice(charact)

    print("Generated Password: " , password)