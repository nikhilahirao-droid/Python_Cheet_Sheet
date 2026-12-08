numbers = [10, 20, 30, 40]
numbers2 = [1,2,3,4,5]

numbers[1] = 99
numbers.append(41) # add 40 at end
numbers.append([3, 4]) #[1, 2, 3, [3, 4]]
numbers.insert(5,99) # add something at particular postion(index,value)
numbers.extend(numbers2) # It adds the elements of another iterable/list.
numbers.remove(30) # remove specific value
numbers.remove(40) # removes an element using its index.


# del numbers --->  delete the entire list




print(numbers)
print(len(numbers))