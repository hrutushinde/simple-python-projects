
"""
DECORATOR PRACTICE
"""

from functools import wraps

# 1. Decorator to convert returned string to uppercase
def uppercase_output(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper


# 2. Decorator to execute a function 3 times
def repeat(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for i in range(3):
            func(*args, **kwargs)
    return wrapper


# 3. Decorator to print function arguments
def show_arguments(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Arguments:", args)
        print("Keyword arguments:", kwargs)
        return func(*args, **kwargs)
    return wrapper


# 4. Decorate a function that multiplies two numbers
@show_arguments
def multiply(a, b):
    return a * b


# Testing uppercase_output
@uppercase_output
def greet():
    return "hello hrutu"


# Testing repeat
@repeat
def say_hello():
    print("Hrutu Shinde!")


# Testing show_arguments
@show_arguments
def add(a, b):
    return a + b


if __name__ == "__main__":

    print("UPPERCASE DECORATOR")
    print(greet())

    print("\nREPEAT DECORATOR")
    say_hello()

    print("\nSHOW ARGUMENTS DECORATOR")
    result = add(10, 20)
    print("Result:", result)

    print("\nMULTIPLY DECORATOR")
    result = multiply(5, 4)
    print("Product:", result)
