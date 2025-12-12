# Union
set1 = {'kiwi', "mango", "banana", 'peach'}
set2 = {'peach', 'banana', 'Pineapple', 'grapes', 'apple'}
set3  = set1.union(set2)
print(set3)

# you can also union with tuple and list 
thistuple = ("avacado", 'oranges')
set4 = set3.union(thistuple)
print(set4)
print(set1)