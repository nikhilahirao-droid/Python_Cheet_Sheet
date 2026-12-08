# TUPLES CANNOT BE MODIFIED AT ALL

numbers = (10, 20, 30, 40) 
# different type of bracket
# or

numbers2 = 10, 20, 30

print(numbers)
print(numbers[0])     # 10
print(numbers[-1])    # 40

a = (10, 20, 30, 40 ,10 )

print(a.count(10)) #count number of times 10 comes
print(a.index(20)) # finds index of the val
print(len(a))     # 4
print(max(a))     # 40
print(min(a))     # 10
print(sum(a))     # 100

b = (10)

print(type(a))

c = (10,)
# the comma gives type of it without comma it treats as int or whatever
print(type(c))
