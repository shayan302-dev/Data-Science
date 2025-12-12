"""The extend() method adds all elements from another iterable 
 (list, tuple, string, set, etc.) to the end of the list."""

list_fruit = [ 'Mango' , 'kiwi' ]
list_extend_fruit = ['banana' , 'peach']

list_fruit.extend(list_extend_fruit)
print(list_fruit)
print(list_extend_fruit)

extend_with_tuple = ('watermelon' , 'grapes' )
list_fruit.extend(extend_with_tuple)
print(list_fruit)