def get_book_text(path_to_book):
    with open(path_to_book) as f:
        book = f.read()
    return book




def main():
    import sys
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit([1])

    from stats import word_count
    from stats import character_counts
    from stats import ordered_by_count

    book = get_book_text(sys.argv[1])
    char_ct = character_counts(book)
    ordered_count = ordered_by_count(char_ct)

    print('============ BOOKBOT ============')
    print('Analyzing book found at books/frankenstein.txt...')
    print('----------- Word Count ----------')
    print('Found', word_count(book), 'total words')
    print('--------- Character Count -------')
    
    for i in ordered_count:
        
        print(i["char"], ": ", i["num"], sep = "")
    # print(ordered_count)
    print('============= END ===============')



main()