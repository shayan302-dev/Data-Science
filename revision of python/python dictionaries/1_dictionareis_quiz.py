# 1. Given the dictionary below, write code to:
#    a) Add a new key 'email' with value 'shayyan@email.com'
#    b) Change the value of 'age' to 22
#    c) Remove the 'courses' key

student = {
    'name': 'shayyan',
    'age': 21,
    'courses': ['math', 'comp_science']
}
print(student) # Origianl dictionary
student['email'] = 'shayyan@gmail.com' # a) add a new key email
student['age']  = 22 # b) changed the value of age to 22
student.pop('courses') # c) removed the courses key 
print(student)