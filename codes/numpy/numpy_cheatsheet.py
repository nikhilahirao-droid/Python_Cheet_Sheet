# pyright: reportUndefinedVariable=false

# NUMPY — COMPLETE EXAM CHEAT SHEET
# Module 3.1 | Short meaning + syntax

# 1. IMPORT
import numpy as np                 # Imports NumPy as np
np.__version__                     # Check NumPy version

# 2. CREATING ARRAYS
np.array([1, 2, 3])                # Create array from list
np.zeros(5)                        # Array of 5 zeros (default float)
np.ones(5)                         # Array of 5 ones (default float)
np.zeros(5, dtype=int)             # 5 integer zeros
np.ones(5, dtype=int)              # 5 integer ones
np.arange(1, 10, 2)                # start, stop (excluded), step   
np.linspace(1, 10, 5)              # 5 evenly spaced values; endpoints included

# 3. DIMENSIONS
# 1-D: [1, 2, 3]
# 2-D: [[1, 2], [3, 4]]
# 3-D: [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
# 3-D shape: (blocks, rows, columns)
# 3-D indexing: a[block, row, column]
# NumPy arrays are homogeneous: elements have a common data type.

# 4. ATTRIBUTES
a.shape                            # Shape/dimensions
a.size                             # Total number of elements
a.ndim                             # Number of dimensions
a.dtype                            # Data type of elements

# 5. 1-D INDEXING & SLICING
a[0]                               # First element
a[3]                               # Element at index 3
a[-1]                              # Last element
a[-2]                              # Second-last element
a[1:4]                             # Index 1 to 3; stop excluded
a[:3]                              # First 3 elements
a[2:]                              # From index 2 to end
a[:]                               # Entire array
a[::2]                             # Every second element
a[::-1]                            # Reverse array
a[start:stop:step]                 # General slicing; stop excluded

# 6. 2-D INDEXING & SLICING
a[row, column]                     # Access one element
a[0, 2]                            # Row 0, column 2
a[0, :]                            # Entire first row
a[1, :]                            # Entire second row
a[:, 0]                            # Entire first column
a[:, 1]                            # Entire second column
a[0:2, 1:3]                        # Selected rows and columns
# ':' means select all elements along that dimension.

# 7. MODIFYING & ITERATING
a[0] = 100                         # Modify element
a[1, 2] = 500                      # Modify 2-D element
a[0:2] = [10, 20]                  # Modify slice
# NumPy arrays are mutable.
for x in a:
    print(x)                       # Iterate through elements
a * 2                              # Vectorized alternative: multiply all by 2

# 8. ELEMENT-WISE OPERATORS
a + b                              # Addition
a - b                              # Subtraction
a * b                              # Element-wise multiplication
a / b                              # Element-wise division
a // b                             # Floor division
a ** 2                             # Power
a % 2                              # Modulus
np.add(a, b)                       # Addition function
np.subtract(a, b)                  # Subtraction function
np.multiply(a, b)                  # Multiplication function
np.divide(a, b)                    # Division function

# 9. BROADCASTING
a + 10                             # Add 10 to every element
a * 5                              # Multiply every element by 5
# Broadcasting compares dimensions from right to left.
# Each pair of dimensions must be equal OR one dimension must be 1.
# Example: (3, 1) and (1, 3) are compatible; result shape is (3, 3).
# Example: (2, 3) and (2, 4) are not compatible.

# 10. MATHEMATICAL FUNCTIONS / UFUNCS
np.sqrt(a)                         # Square root
np.exp(a)                          # Exponential (e^x)
np.log(a)                          # Natural logarithm
np.sin(a)                          # Sine
np.cos(a)                          # Cosine
# Ufuncs perform fast element-wise operations.

# 11. AGGREGATES
a.sum()                            # Sum
a.mean()                           # Average
a.min()                            # Minimum
a.max()                            # Maximum
a.std()                            # Standard deviation
np.sum(a), np.mean(a)              # NumPy aggregate functions
np.min(a), np.max(a), np.std(a)    # NumPy aggregate functions

# 12. SORTING
np.sort(a)                         # Returns a new sorted array; original unchanged
a.sort()                           # Sorts original array in-place; returns None
np.sort(a)[::-1]                   # Descending order

# 13. RESHAPE
a.reshape(2, 3)                    # Change to 2 rows, 3 columns
a.reshape(3, 2)                    # Change to 3 rows, 2 columns
# Total number of elements must stay the same.

# 14. FLATTEN & RAVEL
a.flatten()                        # Convert to 1-D; always creates a copy
a.ravel()                          # Convert to 1-D; returns a view when possible
# ravel() may create a copy if a view is not possible.

# 15. RELATIONAL OPERATORS
a > 10                             # Greater than
a < 10                             # Less than
a >= 10                            # Greater than or equal
a <= 10                            # Less than or equal
a == 10                            # Equal
a != 10                            # Not equal
# Returns a Boolean array (True/False).

# 16. BOOLEAN MASKING
mask = a > 20                      # Create Boolean mask
a[mask]                            # Filter using mask
a[a > 20]                          # Select values > 20
a[a < 20]                          # Select values < 20
a[a == 20]                         # Select values equal to 20
np.sum(mask)                       # Count True values
# condition -> Boolean array; a[condition] -> filtered values.
# Combine conditions using parentheses:
(a > 10) & (a < 50)                # AND
(a < 10) | (a > 50)                # OR
~(a > 10)                          # NOT

# 17. MATRIX MULTIPLICATION
A * B                              # Element-wise multiplication
np.dot(A, B)                       # Matrix multiplication
A @ B                              # Matrix multiplication
# * = element-wise; @ / dot = matrix multiplication.
# If A is (m, n) and B is (n, p), result shape is (m, p).

# 18. AXIS-WISE OPERATIONS & TRANSPOSE
a.sum(axis=0)                      # Column-wise sum (down columns)
a.sum(axis=1)                      # Row-wise sum (across rows)
a.mean(axis=0)                     # Column-wise mean
a.mean(axis=1)                     # Row-wise mean
a.min(axis=0)                      # Column-wise minimum
a.max(axis=1)                      # Row-wise maximum
a.std(axis=0)                      # Column-wise standard deviation
a.std(axis=1)                      # Row-wise standard deviation
a.T                                # Transpose rows and columns
# axis=0 -> down columns; axis=1 -> across rows.
# Same axis rule applies to sum(), mean(), min(), max(), std().

# 19. STACKING
np.hstack((a, b))                  # Horizontal stacking / side by side
np.vstack((a, b))                  # Vertical stacking / top to bottom

# 20. SPLITTING
np.split(a, 3)                     # Split into 3 equal parts
# For integer number of sections, array length must divide evenly.

# 21. COPY VS VIEW
b = a.copy()                       # Independent copy; separate data
b = a.view()                       # View; shares underlying data
# copy -> independent; view -> shared data.
# Basic slicing normally returns a view; changes may affect the original.

# 22. FANCY INDEXING
a[[0, 2, 4]]                       # Select elements at specified indices
# Fancy indexing always returns a copy.

# 23. np.where()
np.where(condition, true_value, false_value)  # Choose value based on condition
np.where(a > 25, 1, 0)             # 1 if condition is True, otherwise 0
np.where(a < 20, -1, a)            # Replace values below 20 in the result
np.where(a > 25)                   # One-argument form: returns matching indices
# np.where() returns a result; it does not automatically modify the original array.

# 24. ADDITIONAL LAB-PRACTICAL FUNCTIONS
np.random.randint(15, 46, 30)      # 30 random integers from 15 to 45 (46 excluded)
np.argmax(a)                       # Index of maximum element
np.argmin(a)                       # Index of minimum element
np.linalg.det(A)                   # Determinant of square matrix A
np.cumsum(a)                       # Cumulative sum
np.cumprod(a)                      # Cumulative product
np.eye(4)                          # 4 x 4 identity matrix
np.vectorize(function)             # Vectorize a Python function
# np.max(a) gives the maximum VALUE; np.argmax(a) gives its INDEX.

# 25. MOST IMPORTANT EXAM TRAPS
# • * is element-wise, NOT matrix multiplication.
# • Use @ or np.dot() for matrix multiplication.
# • axis=0 -> down columns; axis=1 -> across rows.
# • reshape() requires the same total number of elements.
# • Slice stop is excluded.
# • a > 20 gives Boolean values; a[a > 20] filters values.
# • copy() is independent; view() shares underlying data.
# • Broadcasting requires compatible dimensions, checked right to left.
# • np.sort(a) returns a sorted array; a.sort() modifies the original and returns None.
# • flatten() always copies; ravel() returns a view when possible.
# • Basic slicing normally returns a view; fancy indexing always returns a copy.
# • np.where() returns a result; it does not automatically change the original.
# • np.split(a, n) requires equal divisions when n is an integer.
# • / is normal division; // is floor division.
# • np.argmax() returns an index; np.max() returns a value.

# 26. 30-SECOND REVISION
import numpy as np
np.array()                         # Create
np.zeros()                         # Zeros
np.ones()                          # Ones
np.arange()                        # Range with step
np.linspace()                      # Evenly spaced values

a.shape                            # Shape
a.size                             # Total elements
a.ndim                             # Dimensions
a.dtype                            # Data type

a[0]                               # Index
a[row, column]                     # 2-D index
a[start:stop:step]                 # Slice

a+b, a-b, a*b, a/b
a//b, a**2, a%2

np.sqrt(a), np.exp(a), np.log(a)
np.sin(a), np.cos(a)

a.sum(), a.mean(), a.min(), a.max(), a.std()
np.sort(a), a.sort()
a.reshape()
a.flatten(), a.ravel()

a > 10
a[a > 10]

A @ B
np.dot(A, B)

a.sum(axis=0)
a.sum(axis=1)
a.T

np.hstack(), np.vstack(), np.split()
a.copy(), a.view()
a[[0, 2, 4]]
np.where()

np.random.randint()
np.argmax(), np.argmin()
np.linalg.det()
np.cumsum(), np.cumprod()
np.eye()

# Creating 2-D and 3-D arrays

a = np.array([[1, 2, 3], [4, 5, 6]])  # Create 2-D array

b = np.array([[[1, 2], [3, 4]],
              [[5, 6], [7, 8]]])      # Create 3-D array

b[0, 1, 0]                           # Access block 0, row 1, column 0


# Section 7 — Iterating

for x in a:                           # 1-D: iterates over elements
    print(x)

for row in b:                         # 2-D: iterates over rows
    print(row)

a * 2                                 # Vectorised operation; avoids a loop


# Source basis: Module 3.1 NumPy lecture PPT and Experiment 7 lab manual.
