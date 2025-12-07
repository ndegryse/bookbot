import stats

def get_book_text(file_path):
    with open(file_path) as f:
        file_to_string = f.read()
    return file_to_string

def main():
   stats.character_count(get_book_text("books/frankenstein.txt"))

main()