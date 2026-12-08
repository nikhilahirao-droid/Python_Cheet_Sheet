text = "Python is powerful and Python is easy"


text[0]                 # Access character
text[1:5]               # Slice
text[::-1]              # Reverse

text.upper()            # Uppercase
text.lower()            # Lowercase
text.title()            # Title case
text.capitalize()       # First letter uppercase
text.swapcase()         # Swap cases

text.center(20, "*")    # Center
text.ljust(20, "-")     # Left align
text.rjust(20, "-")     # Right align

text.strip()            # Remove both-side whitespace
text.lstrip()           # Remove left whitespace
text.rstrip()           # Remove right whitespace

text.find("x")          # Find position
text.index("x")         # Find position
text.replace("a","b")   # Replace
text.count("x")         # Count

text.split(",")         # String → list
",".join(list)          # List → string

text.startswith("x")    # Starts with?
text.endswith("x")      # Ends with?

text.isalpha()          # Only letters?
text.isdigit()          # Only digits?
text.isalnum()          # Letters/digits?
text.isspace()          # Only whitespace?

# characters = string.ascii_letters + string.digits + string.punctuation