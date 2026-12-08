# # CREATE A MODULE
# # File: mymath.py

# def add(a, b):
#     return a + b

# def square(n):
#     return n * n

# pi_value = 3.14159


# # IMPORT MODULE
# # import mymath

# mymath.add(5, 3)          # Use function
# mymath.square(4)          # Use function
# mymath.pi_value           # Use variable


# # IMPORT SPECIFIC ITEMS
# # from mymath import add, square

# add(10, 20)               # Directly use function
# square(6)


# # ALIAS
# # import mymath as mm

# #mm.add(7, 8)               # mm = mymath


# # SEE MODULE CONTENTS
# # import mymath

# #dir(mymath)                # Lists names inside module


# # MAIN CHECK
# if __name__ == "__main__":
#     print("Running directly")     # Runs only when file is executed directly


# # MODULE SEARCH PATH
# import sys

# sys.path                    # Folders Python searches for modules


# # PACKAGE
# # Folder containing related modules:
# #
# # mypackage/
# # ├── __init__.py
# # ├── module1.py
# # └── module2.py

# # import mypackage.module1