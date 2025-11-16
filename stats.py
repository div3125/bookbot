def get_total_words(text):
    return len(text.split())


def get_char_counts(text):
    counts = {}
    for char in text:
        char = char.lower()
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1

    return counts


def get_sorted_char_counts(char_counts):
    char_list = [{"char": c, "num": n} for c, n in char_counts.items() if c.isalpha()]
    char_list.sort(key=lambda i: i["num"], reverse=True)
    return char_list
