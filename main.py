import sys
from stats import get_num_words, get_chars_dict, sort_chars

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv) == 2:
        filepath = sys.argv[1]
    else:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)


    book_text = get_book_text(filepath)
    words = get_num_words(book_text)
    character = get_chars_dict(book_text)
    chars_sorted = sort_chars(character)

    
    print(f"=========== BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print(f"---------- Word Count ----------")
    print(f"Found {words} total words")
    print(f"------- Character Count --------")
    for item in chars_sorted:
        ch= item["char"]
        if not ch.isalpha():
            continue
        print(f"{ch}: {item['num']}")
    print(f"============== END =============")



if __name__ == "__main__":
    main()






