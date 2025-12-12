"""
if persentage is greater then 90 it prints grade is A.
if greater then 80 then grade is B
if greater then 70 then grade is C
if greater then 60 then grade is D
if greater then 50 then gread is E
if below 50 then F (Fail)
"""

marks = int(input("Enter Your marks to check your grade: "))
if marks >= 50:
    if marks >= 90:
        print("Your Grade is A")
    elif marks >= 80:
        print('Your grade is B')
    elif marks >= 70:
        print("Your grade is C")
    elif marks >= 60:
        print("Your grade is D")
    elif marks >= 50:
        print('your grade is E')

else:
    print("Sorry you are fail")
