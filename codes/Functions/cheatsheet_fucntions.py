# BASIC FUNCTION
def greet():
    print("Hello")                 # Define function

greet()                            # Call function


# PARAMETER & ARGUMENT
def add(a, b):
    return a + b                   # Parameters: a, b

add(10, 20)                        # Arguments: 10, 20


# RETURN
def square(x):
    return x * x                   # Sends value back

result = square(5)


# POSITIONAL ARGUMENT
def add(a, b):
    return a + b

add(10, 20)                        # Matched by position


# KEYWORD ARGUMENT
add(a=10, b=20)                    # Matched by name


# DEFAULT ARGUMENT
def greet(name="User"):
    print("Hello", name)

greet()                            # Uses default value
greet("Aman")                      # Uses given value


# VARIABLE-LENGTH ARGUMENTS
def add(*args):
    return sum(args)               # Multiple positional arguments

def student(**kwargs):
    print(kwargs)                  # Multiple keyword arguments


# NESTED FUNCTION
def outer():
    def inner():
        print("Hello")              # Function inside function
    inner()

outer()


# COMMON TERMS
def add(a, b):                     # Function definition
    return a + b

add(10, 20)                        # Function call


# Recursion

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))