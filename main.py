import stats
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        file_to_string = f.read()
    return file_to_string

def main():
    if len(sys.argv) <= 1:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    text_as_string = get_book_text(sys.argv[1])
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}")
    print("----------- Word Count ----------")
    stats.count_words(text_as_string)
    print("--------- Character Count -------")
    stats.sort_characters(stats.character_count(text_as_string))
   

main()