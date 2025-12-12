student = {
    'name': "shayyan",
    "age": 21,
    "courses": ['math', 'comp_science']
}
print(student)

# key() method
print(student.keys()) # returns all the keys in the dicitonary

# values() method
print(student.values()) # returns all the values in the dictionary

# items() method
print(student.items()) # returns all the key value pairs in the dictionary as tuples in a list

# clear () method
# student.clear() removes all the elements from the dictionray

# copy() method
student2 = student.copy() # creates a shallow copy of the dictionary
print(student2)

# pop() method
student.pop('age')  # removes the key value pair wit the specified key and returns the value
print(student) # 'age' key value pair is removed

# popitem() method
student.popitem() # removes the last inserted key value pair
print(student)

# update() method
student.update({'name': 'ali', 'age': 21})
print(student) # updates the existing key value pair or adds a new key value pair if the key does not exist

# setdefault() method
print(student.setdefault('name','default name'))# returns the value of the specified key if it exists otherwiswe add the key with the specified value 
print(student.setdefault('address', 'default adress')) # 'address' key does not exist so it is added with the specified value
print(student)

# get() method
print(student.get('name')) # returns the value of the specified key if it exists otherwise it return None