import os
from word_counting_function import find_word_count

# show the working directory and contents

current_directory = os.getcwd()
print("Current Working Directory:", current_directory)
print("Contents of the Directory:", os.listdir(current_directory))

# ask user to input what file/directory they want to go to & keep going until valid
while True:
    path_input = input("Enter the file or directory you would like to go to: ")
    if os.path.isfile(path_input) or os.path.isdir(path_input):
        break
    print("Sorry, that is not a valid path. Please try again!")

# finding the word to count
search_word = input("Enter the word you would like to count: ")

# make sure word is either one or two words
if len(search_word.split()) > 2:
    raise ValueError("You can only search for one word or two-word phrase") 

# finding case sensitivity 
case_choice = input("Do you want the count to be case sensitive? (yes/no) ")

# get files ready to search
files_search = []

if os.path.isfile(path_input):
    files_search.append(path_input)
else:
    for file in os.listdir(path_input):
        full_path = os.path.join(path_input, file)
        if os.path.isfile(full_path):
            files_search.append(full_path)

# uses the function to count thr word that the user inputed
for file_path in files_search:
    word_count = find_word_count(file_path, search_word, case_choice)
    results_message = f"The word {search_word} was found {word_count} times in this file {file_path}"
    print(results_message)
    

with open("wordcount_results.txt", mode = "w") as results_file:
    results_file.write(results_message)

print("Results have also been saved to wordcount_results.txt")