#PYTHON TUPLES — COMPLETE CHEAT SHEET

#1. CREATING A TUPLE
t = (10, 20, 30, 40)

# Single-element tuple needs a comma
t = (10,)       # Tuple
x = (10)        # Integer, NOT tuple

# Parentheses are optional
t = 10, 20, 30


#2. ACCESSING ELEMENTS
t = (10, 20, 30, 40, 50)

t[0]      # 10
t[2]      # 30
t[-1]     # 50
t[-2]     # 40


#3. SLICING
t = (10, 20, 30, 40, 50)

t[1:4]     # (20, 30, 40)
t[:3]      # (10, 20, 30)
t[2:]      # (30, 40, 50)
t[::2]     # (10, 30, 50)
t[::-1]    # (50, 40, 30, 20, 10)

# Syntax: tuple[start : stop : step]


#5. LENGTH
t = (10, 20, 30, 40)
len(t)     # 4


#6. MEMBERSHIP
t = (10, 20, 30, 40)

20 in t       # True
50 in t       # False


#7. TUPLE METHODS

# count() → counts occurrences
t = (10, 20, 10, 30, 10)
t.count(10)       # 3

# index() → first position
t = (10, 20, 30, 20)
t.index(20)       # 1


#8. LOOPING
t = (10, 20, 30, 40)

for x in t:
    print(x)


#9. CONCATENATION
a = (1, 2, 3)
b = (4, 5, 6)

c = a + b
# (1, 2, 3, 4, 5, 6)


#10. REPETITION
t = (1, 2)

t * 3
# (1, 2, 1, 2, 1, 2)


# Swapping
a = 10
b = 20
a, b = b, a


#12. NESTED TUPLE
t = ((1, 2), (3, 4), (5, 6))

t[0]       # (1, 2)
t[0][1]    # 2


#1#3. CONVERT LIST ↔ TUPLE

# List → Tuple
lst = [10, 20, 30]
t = tuple(lst)

# Tuple → List
t = (10, 20, 30)
lst = list(t)


#14. min(), max(), sum()
t = (10, 20, 30, 40)

min(t)     # 10
max(t)     # 40
sum(t)     # 100


#15. TUPLE vs LIST

# LIST:  [10, 20, 30]
# - Mutable
# - Can change elements
# - append(), remove(), etc.

# TUPLE: (10, 20, 30)
# - Immutable
# - Cannot change elements
# - Main methods: count(), index()


# 16. MOST IMPORTANT SYNTAX

t = (10, 20, 30)    # Create
t[0]                # Access
t[-1]               # Negative index
t[1:3]              # Slice
t[::-1]             # Reverse
len(t)              # Length
t.count(10)         # Count
t.index(20)         # Position
20 in t             # Membership

for x in t:
    print(x)

a, b, c = t         # Unpacking
list(t)             # Tuple → List
tuple(lst)          # List → Tuple
#t1 + t2             # Join
t * 3               # Repeat
