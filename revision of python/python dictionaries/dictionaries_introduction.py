student = {
    'name': "shayyan",
    "age": 21,
    "courses": ['math', 'comp_science']
}
print(student['name'])
print(student['courses'])
print(student['courses'][1])
print(student.get("name")) # if the key exists,
# it returns the value otherwise it return None

# Adding a new key value pair
student['phone'] = '555-5555'
print(student)
print(student['phone'])

# updating an existing key value pair
student['name'] = 'Ali'
print(student)

# if you try to access a key that doesn't exist using[],
# you will get a key error
# print(student["address"]) # keyerror

# to avoid keyerror use the get method
print(student.get("address"))# returns none