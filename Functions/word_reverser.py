def reverse_words(sentence):
    reversed_words = []

    for word in sentence.split():
        reversed_words.append(word[::-1])

    return " ".join(reversed_words)


print(reverse_words("Hello Python Developer"))
