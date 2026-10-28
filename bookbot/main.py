import sys
from stats import how_many_words
from stats import how_many_letters
from stats import chars_dict_to_sorted_list

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)


def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents

def print_report(path, words, sortedlist):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}")
    print("----------- Word Count ----------")
    print(f"Found {words} total words")
    print("--------- Character Count -------")
    
    for char, count in sortedlist:
        if char.isalpha():
            print(f"{char}: {count}")
        

    print("============= END ===============")

def main():
    path = sys.argv[1]
    text = get_book_text(path)
    num_words = how_many_words(text)
    num_letters = how_many_letters(text)
    sorted_num_letters = chars_dict_to_sorted_list(num_letters)
    report = print_report(path, num_words, sorted_num_letters)

main()
