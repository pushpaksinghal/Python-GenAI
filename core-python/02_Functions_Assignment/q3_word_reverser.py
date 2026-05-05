# Problem 3: Word Reverser
# Return the sentence with each word reversed individually.

def reverse_words(sentence):
    return " ".join(word[::-1] for word in sentence.split())

print(reverse_words("Hello Python Developer"))  # Expected: olleH nohtyP repoleveD
