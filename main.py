import sys

from stats import get_total_words, get_char_counts, get_sorted_char_counts


def get_book_text(file_path):
    with open(file_path, 'r') as fp:
        return fp.read()


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        exit(1)

    path = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    book_text = get_book_text(path)
    print("----------- Word Count ----------")
    num_words = get_total_words(book_text)
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    sorted_char_counts = get_sorted_char_counts(get_char_counts(book_text))
    for char_count_pair in sorted_char_counts:
        print(f"{char_count_pair['char']}: {char_count_pair['num']}")
    print("============= END ===============")


main()

