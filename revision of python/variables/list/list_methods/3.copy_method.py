# copy() method creates the shallow copy of the list
# it create new list with the same elemetns
# changes in new list will not affect the original list

original_list = [ "hello" , "shayyan" , "num3" , "world" ]
copy_of_origianl_list = original_list.copy()
print(original_list)
print(copy_of_origianl_list)

# Now changes in copy list does not affect the original_list
copy_of_origianl_list.append("watermelom")
print(original_list)
print(copy_of_origianl_list)

