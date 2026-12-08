# FOR LOOP

numbers = 10


for i in range(5):                  # 0 to 4
    print(i)

for i in range(1, 6):               # 1 to 5
    print(i)

for i in range(1, 10, 2):           # Start, stop, step
    print(i)

for i in range(5, 0, -1):           # Countdown
    print(i)

for x in numbers:                   # Loop through list
    print(x)

for ch in "Python":                 # Loop through string
    print(ch)

total = 0
for i in range(1, 6):               # Calculate sum
    total += i

for i in range(1, 11):              # Loop + condition
    if i % 2 == 0:
        print(i)