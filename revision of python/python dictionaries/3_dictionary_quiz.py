"""
Invert a Dictionary
Write a program to swap the keys and values of a dictionary. Example:
"""
original_dict = {'a': 1, 'b': 2, 'c': 3}
inverted_dict = {}  # empty dictionary to store inverted key-value pairs

for key, value in original_dict.items():
    inverted_dict[value] = key  # swap key and value

print(inverted_dict)
