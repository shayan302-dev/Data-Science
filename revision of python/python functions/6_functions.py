# write a function to print the elements of the list in a single line (list is the parameter)

def elements_list(a):
    for i in a:
        print(i, end=" ")
x = ['mango', 'banana', 'helloworld', 'grapes']
elements_list(x)