"""

Student Grades
Write a program that stores students’ names as keys and their marks as values in a dictionary. Then:

Print the student with the highest marks.

Print the student with the lowest marks.
"""

students_marks = {
    "shayyan": 59,
    "ali": 89,
    "ahmed": 45,
    'noman' : 42,
}
highest_student = max(students_marks, key = students_marks.get) # GET the vaue of the key with the highest value
lowest_student  = min(students_marks, key  = students_marks.get) # get the value of the key with the loest vlaues
print(f"student with highes marks is {highest_student} with marks {students_marks[highest_student]}")
print(f'student with lowest marks is {lowest_student} with marks {students_marks[lowest_student]}')