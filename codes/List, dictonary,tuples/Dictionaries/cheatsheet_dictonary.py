# PYTHON DICTIONARIES — COMPLETE CHEAT SHEET


# 1. CREATING A DICTIONARY

d = {
    "name": "Anshuman",
    "age": 19,
    "marks": 85
}

# Empty dictionary
d = {}


# 2. KEY AND VALUE

# Dictionary stores data as:
# key : value

d = {"name": "Anshuman", "age": 19}

# Keys
# "name", "age"

# Values
# "Anshuman", 19

# Keys must be unique.


# 3. ACCESSING VALUES

d = {"name": "Anshuman", "age": 19}

print(d["name"])       # Anshuman
print(d["age"])        # 19

# Using get()
print(d.get("name"))   # Anshuman
print(d.get("city"))   # None

# get() avoids an error if the key does not exist.


# 4. ADDING / UPDATING ITEMS

d = {"name": "Anshuman", "age": 19}

# Add new key-value pair
d["city"] = "Mumbai"

# Update existing value
d["age"] = 20


# 5. DELETING ITEMS

d = {"name": "Anshuman", "age": 19, "city": "Mumbai"}

# Remove using key
del d["age"]

# Remove and return value
x = d.pop("city")

# Remove last inserted item
d.popitem()

# Delete all items
d.clear()


# 6. CHECKING A KEY

d = {"name": "Anshuman", "age": 19}

print("name" in d)       # True
print("city" in d)       # False

# 'in' checks KEYS.


# 7. LENGTH

d = {"a": 10, "b": 20, "c": 30}

print(len(d))       # 3


# 8. DICTIONARY METHODS

d = {"a": 10, "b": 20, "c": 30}

d.keys()       # All keys
d.values()     # All values
d.items()      # Key-value pairs
d.get("a")     # Value of key
d.update({"d": 40})  # Add/update items
d.pop("a")     # Remove specific key
d.popitem()    # Remove last item
d.clear()      # Empty dictionary
d.copy()       # Copy dictionary


# 9. LOOP THROUGH KEYS

d = {"name": "Anshuman", "age": 19}

for key in d:
    print(key)


# 10. LOOP THROUGH VALUES

for value in d.values():
    print(value)


# 11. LOOP THROUGH KEY AND VALUE

for key, value in d.items():
    print(key, value)


# 12. UPDATE() METHOD

d = {"name": "Anshuman", "age": 19}

d.update({"age": 20, "city": "Mumbai"})

# Existing key → updated
# New key → added


# 13. NESTED DICTIONARY

students = {
    "student1": {
        "name": "A",
        "marks": 85
    },
    "student2": {
        "name": "B",
        "marks": 90
    }
}

print(students["student1"]["name"])
print(students["student2"]["marks"])


# 14. DICTIONARY WITH LIST VALUES

d = {
    "marks": [80, 85, 90],
    "subjects": ["Math", "Python", "Networks"]
}

print(d["marks"][1])       # 85
print(d["subjects"][0])    # Math


# 15. DICTIONARY COMPREHENSION

# Basic
squares = {x: x*x for x in range(1, 6)}

# Result:
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# With condition
even = {x: x*x for x in range(1, 11) if x % 2 == 0}


# 16. SORTING DICTIONARY

d = {"c": 30, "a": 10, "b": 20}

# Sort by keys
for key in sorted(d):
    print(key, d[key])


# 17. FINDING SUM / MAX / MIN

d = {"a": 10, "b": 20, "c": 30}

print(sum(d.values()))       # 60
print(max(d.values()))       # 30
print(min(d.values()))       # 10


# 18. DICTIONARY FROM TWO LISTS

keys = ["a", "b", "c"]
values = [10, 20, 30]

d = dict(zip(keys, values))

# {'a': 10, 'b': 20, 'c': 30}


# 19. COPY

d1 = {"a": 10, "b": 20}

d2 = d1.copy()


# 20. IMPORTANT DIFFERENCE: [] vs get()

d = {"name": "Anshuman"}

# d["age"]          # KeyError because age doesn't exist
print(d.get("age"))  # None


# 21. MOST IMPORTANT SYNTAX

d = {"a": 10, "b": 20}

print(d["a"])            # Access
d["c"] = 30              # Add
d["a"] = 100             # Update
del d["a"]               # Delete
d.pop("b")               # Delete and return
print(d.keys())          # Keys
print(d.values())        # Values
print(d.items())         # Key-value pairs
print(len(d))            # Number of pairs
print("a" in d)          # Check key

for key in d:
    print(key)

for value in d.values():
    print(value)

for key, value in d.items():
    print(key, value)

d.update({"x": 50})
d.clear()


# EXAM TRAPS

# 1. Dictionary uses {key: value}.
# 2. Keys must be unique.
# 3. Values can be duplicated.
# 4. d["key"] gives KeyError if the key doesn't exist.
# 5. d.get("key") returns None if the key doesn't exist.
# 6. 'in' checks dictionary KEYS.
# 7. keys() gives keys.
# 8. values() gives values.
# 9. items() gives key-value pairs.
# 10. update() adds new keys and updates existing keys.
# 11. pop() removes a specified key.
# 12. popitem() removes the last inserted pair.
# 13. Dictionary comprehension uses:
#     {key: value for item in iterable}