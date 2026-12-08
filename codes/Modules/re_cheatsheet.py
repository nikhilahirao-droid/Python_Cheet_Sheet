# import re

# FUNCTIONS
# match()    → beginning only
# search()   → anywhere
# findall()  → all matches → list
# sub()      → replace matches
# compile()  → reusable pattern

# CHARACTERS
# .      → any character
# \d     → digit
# \D     → non-digit
# \w     → word character
# \W     → non-word
# \s     → whitespace
# \S     → non-whitespace
# \.     → for dot


# QUANTIFIERS
# *      → 0 or more
# +      → 1 or more
# ?      → 0 or 1
# {n}    → exactly n
# {n,}   → n or more
# {n,m}  → n to m

# SETS & SYMBOLS
# [abc]      → a/b/c
# [a-z]      → lowercase
# [A-Z]      → uppercase
# [0-9]      → digits
# [^abc]     → NOT a/b/c
# ^          → beginning
# $          → end
# ()         → group
# |          → OR

# COMMON PATTERNS
# \d+          → one or more digits
# ^[A-Za-z]+$  → only letters
# ^\d+$       → only digits
# ^\d{10}$    → exactly 10 digits
# ^[A-Za-z0-9]+$ → letters + digits

# EXAMPLE
# text = "My number is 98765"

# re.findall(r"\d+", text)       → ['98765']
# re.sub(r"\d+", "XXXXX", text)  → "My number is XXXXX"

# REMEMBER:
# match = START
# search = ANYWHERE
# findall = ALL
# sub = REPLACE
# compile = REUSE
