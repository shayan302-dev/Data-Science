"""The index() method returns the position 
(index number) of the first occurrence of a specified element in a list."""

# if element is not found it reutn the value error

fruits = ["apple", "banana", "mango", "peach"]
print(fruits.index("banana"))   # 1
print(fruits.index("apple"))    # 0 

# start to End
print(fruits.index('mango',2)) # checking start from indexing 2 if i put 4 it gives error
 



