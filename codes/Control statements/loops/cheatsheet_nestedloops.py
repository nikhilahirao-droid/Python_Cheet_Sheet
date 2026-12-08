# NESTED LOOPS

for i in range(3):                 # Outer loop
    for j in range(2):             # Inner loop
        print(i, j)

for i in range(3):                 # Rows
    for j in range(3):             # Columns
        print("*", end=" ")
    print()

for i in range(1, 5):              # Increasing pattern
    for j in range(i):
        print("*", end=" ")
    print()

i = 1
while i <= 3:                      # Nested while
    j = 1
    while j <= 3:
        print(i, j)
        j += 1
    i += 1