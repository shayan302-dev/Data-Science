"""
Word Frequency Counter
Write a program that takes a sentence as input and creates a dictionary counting how many times each word appears.
"""
sentence = input("Enter a sentence: ").lower() # convert to lowercase to make the count case insenitive
words = sentence.split() # spliting the sentence into words
words_counts = {} # empty dictionry to store the word counts
for word in words:
    if word in words_counts:
        words_counts[word] +=1 # if the word is already in the dicitonary increment wil count by 1
    else:
        words_counts[word] = 1 # if the word is not in the dictionary add it with count 1
print(words_counts)

