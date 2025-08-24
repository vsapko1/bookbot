def word_count(book_text):
    return len(book_text.split())

def character_counts(book_text):
    book_text_lc = book_text.lower()
    character_count = {}
    alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    for letter in alphabet:
        character_count[letter] = book_text_lc.count(letter)

    return character_count

def sort_on(items):
    return items["num"]

def ordered_by_count(char_ct):
    char_ct_list = []
    for letter in char_ct:
        char_ct_list.append({"char":letter, "num":char_ct[letter]})

    char_ct_list.sort(reverse=True, key=sort_on)
    return char_ct_list
