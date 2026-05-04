from collections import Counter


def top_n_words(text, n):
    words = text.lower().split()
    word_counts = Counter(words)
    return word_counts.most_common(n)


review_text = "great service great product"
print(top_n_words(review_text, 2))
