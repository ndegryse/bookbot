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
    return character_count_dict

def sort_characters(character_count_dict):
    sorted_list_of_char_count = []
    for character in character_count_dict:
        new_dict = {}
        new_dict["char"] = character
        new_dict["num"] = character_count_dict[character]
        sorted_list_of_char_count.append(new_dict)
    sorted_list_of_char_count.sort(reverse=True, key=sort_on)
    for pair in sorted_list_of_char_count:
        print(f"{pair["char"]}: {pair["num"]}")
    
def sort_on(character_count_dict):
    return character_count_dict["num"]