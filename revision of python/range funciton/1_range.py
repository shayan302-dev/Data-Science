# call range with one function with one variable
x = range(10)
print(x)
# you can covert it into the list 
print(list(x))

# Calling name with two arguments

y = range(2,11) # 2 is the starting point and 11 stop point and 11 is actually excluded 
print(list(y))


# calling range with three arguments
z = range(2,11,2) # 2 is the start point than 11 is stop value and 2 is the step means the range 
# is stored the even numbers 
print(list(z))

# using ranges in the for loop
for i in range(2): # it prints the 0, 1 
    print(i)

# using the list to display the images
print(list(range(1,5)))
print(list(range(1,10)))
print(list(range(1,15)))


# slicing range
d = range(10)
print(d[2]) # this wil give the index two value 
print(d[:3]) # here the slicing is the end at means it is a stop point the range come range(0,3)


# membership testing 
r = range(10)
print(6 in r)
print(9 in r) # it gives answers in boolean true and false
print(len(r))