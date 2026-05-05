def find_word_count(file_path, search_word, case_choice):
    with open(file_path) as text_file:
        file_contents = text_file.read()

    if case_choice == "yes":
        word_count = file_contents.count(search_word)
    else:
        word_count = file_contents.casefold().count(search_word.casefold())
    
    return word_count