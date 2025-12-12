"""The insert() method adds an element at a specific position (index) in the list.

It does not replace the item at that index — instead, it shifts the existing elements to the right."""
#  list.insert(index , value)

fruits = ['mango' , "banana" , "kiwi"]
fruits.insert(1 , "peach")
print(fruits)