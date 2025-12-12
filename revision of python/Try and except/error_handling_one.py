user_input = input("Enter the  number: ")
print(f"We are printing the table of {user_input}")

try:
    for i in range(1,11):
        print(f"{user_input} X {i} = {int(user_input) *i}")

except Exception as e:
    print(e)

print("Some line of codes")
print("Program End")