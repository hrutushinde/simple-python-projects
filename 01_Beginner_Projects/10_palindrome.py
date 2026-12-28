"""
This is a palindrome checker,
checks if a word or number is a palindrome or not 
"""

def check_palindrome(value):
    value = str(value).lower().replace(" ","")

    if value == value[::-1]:
        return True
    else:
        return False

print("____PALINDROME CHECKER____")
u_input = input("Enter the word or text: ")

if check_palindrome(u_input):
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")