import sys

from stats import get_char_count, get_num_words, sort_on, sorted_char


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        sys.exit(1)

    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    char_count = get_char_count(text)

    print(f"Found {num_words} total words")
    for char in sorted_char(char_count):
        if char["char"].isalpha():
            print(f"{char['char']}: {char['num']}")


def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


main()
