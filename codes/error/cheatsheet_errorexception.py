# # TYPES OF ERRORS
# Syntax Error              # Wrong Python syntax
# Runtime Error             # Error occurs while program runs
# Logical Error             # Program runs but gives wrong result


# COMMON EXCEPTIONS
SyntaxError               # Invalid syntax
IndentationError          # Wrong indentation
ZeroDivisionError         # Division by zero → 10 / 0
ValueError                # Invalid value → int("abc")
TypeError                 # Incompatible types → 10 + "5"
IndexError                # Invalid index → a[10]
KeyError                  # Dictionary key missing → d["xyz"]
NameError                 # Variable not defined → print(x)
AttributeError            # Invalid attribute/method
FileNotFoundError         # File does not exist
ModuleNotFoundError       # Module cannot be found
ImportError               # Import cannot be performed
RecursionError            # Recursion exceeds limit


# TRY-EXCEPT
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")    # Handles exception


# MULTIPLE EXCEPT
try:
    x = int(input())
    print(10 / x)
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("Cannot divide by zero")


# ELSE
try:
    x = 10 / 2
except ZeroDivisionError:
    print("Error")
else:
    print("Success")                  # Runs if NO exception


# FINALLY
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Error")
finally:
    print("Done")                     # Always runs


# RAISE
raise ValueError("Invalid value")     # Manually create exception


# ASSERT
assert x > 0                          # Raises AssertionError if false


# USer- Defined exception


class MyError(Exception):
    pass

try:
    x = int(input("Enter a number: "))

    if x < 0:
        raise MyError("Number cannot be negative")

except MyError as e:
    print(e)