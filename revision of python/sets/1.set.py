set1 = {1,2,3,4}
set2 = {5,6,7,8,4}
set1.update(set2)
print(set1)

set1.add(9)
set1.add(10)
print(set1)

list1 = [11,12,13]
set1.update(list1)
print(set1)
print(type(set1))

set1.remove(1) # if the item does not exits the remove raised an error
print(set1)

set1.discard(2) # if the item does not exist the discard does not raised an error
print(set1)

set1.pop()  # it removes the random item from the set so you don't know which item will be removed
print(set1)

set1.clear() # this method empty the set
print(set1)

del set2
print(set2)