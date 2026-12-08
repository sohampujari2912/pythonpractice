
sentence = input("Enter a sentence: ")

words = sentence.split()

# Find the longest word
longest = words[0]
for word in words:
    if len(word) > len(longest):
        longest = word

print("Longest word:", longest)