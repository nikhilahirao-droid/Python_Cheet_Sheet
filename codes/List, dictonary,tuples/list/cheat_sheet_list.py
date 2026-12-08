# LISTS

numbers = [10, 20, 30, 40]       # Create a list
numbers[0]                       # Access first element
numbers[-1]                      # Access last element
numbers[1] = 99                  # Change element

numbers.append(50)               # Add one element at end
numbers.insert(1, 99)            # Add at specific index
numbers.extend([60, 70])         # Add multiple elements

numbers.remove(30)               # Remove by VALUE
numbers.pop(2)                   # Remove by INDEX
numbers.pop()                    # Remove last element
del numbers[1]                   # Delete by index

len(numbers)                     # Number of elements
20 in numbers                    # Check if value exists
20 not in numbers                # Check if value doesn't exist

numbers[1:4]                     # Slicing: start included, stop excluded
numbers[:3]                      # From beginning
numbers[2:]                      # From index to end
numbers[::2]                     # Every 2nd element
numbers[::-1]                    # Reverse using slicing

numbers.sort()                   # Sort ascending
numbers.sort(reverse=True)       # Sort descending
numbers.reverse()                # Reverse current order

max(numbers)                     # Largest value
min(numbers)                     # Smallest value
sum(numbers)                     # Sum of values
sum(numbers)/len(numbers)        # Average

numbers.count(10)                # Count occurrences of value
numbers.index(20)                # Find index of first occurrence
numbers.clear()                  # Remove all elements
del numbers                      # Delete entire list