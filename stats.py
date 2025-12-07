def count_words(booktext_as_string):
    num_words = len(booktext_as_string.split())
    print(f"Found {num_words} total words")

def character_count(text_from_book):
    character_count_dict = {}
    lowercase_text = text_from_book.lower()
    for character in lowercase_text:
        if character not in character_count_dict:
            character_count_dict[character] = 1
        else:
            character_count_dict[character] += 1
    print(character_count_dict)
