# LOgin System (simple)
"""
1. take username and password inputshay
2. if username = 'admin' and password = '1234', print login successfully
3. else print "Invalid Credentials"
"""

username = input("Enter the  your username: ")
password = int(input("Enter the password: "))

if username == "admin" and password == 1234:
    print("login successfully")

else:
    print("invalid credentials")