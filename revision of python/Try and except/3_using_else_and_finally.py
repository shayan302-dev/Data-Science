try:
    print(y)
    print('hello')
except NameError:
    print("variable is not defined")
else: # the else will run when no exception block will execute
    print("program ends successfully with no errors")
finally:
    print("something finally")