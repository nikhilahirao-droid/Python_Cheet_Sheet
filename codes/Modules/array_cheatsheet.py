from array import array

a = array('i', [10, 20, 30])  # Create integer array

a[0]                           # Access
a[-1]                          # Negative indexing
a[1:3]                         # Slicing

a.append(40)                   # Add at end
a.insert(1, 15)                # Add at index
a.remove(20)                   # Remove by value
a.pop()                        # Remove last


# 'd' for float values