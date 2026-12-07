# Count word frequency using a dictionary

sentence = input("Enter a sentence: ")

word_count = {}

for word in sentence.lower().split():
    word_count[word] = word_count.get(word, 0) + 1

print("Word frequency:", word_count)
