# Dictionary of words
# Create a program that manages a dictionary of word meanings. The program 
# should allow users to perform the following actions:
# 1. Add a Word: Allow users to add new words along with their meanings to the 
# dictionary.
# 2. Search for Meaning: Enable users to search for the meaning of a word in the 
# dictionary.
# 3. Display All Words: Provide an option to display all words and their meanings 
# currently stored in the dictionary.
# 4. Update Meaning: Implement a feature to update the meaning of an existing 
# word in the dictionary. After updating, display the updated meaning.
# 5. Delete Word: Implement a feature to delete a word and its meaning from the 
# dictionary. Confirm the deletion and handle cases where the word doesn't 
# exist.
# Ensure the program handles invalid inputs gracefully. Use a while loop to keep the 
# program running until the user chooses to exit

# Initialize an empty dictionary to store words and their meanings
dictionary = {} 
while True:
    print("\nDictionary Management System")
    print('1. Add a word')
    print('2. Search for meaning')
    print('3. Display all words')
    print('4. Update meaning')
    print('5. Delete word')
    print('6. Exit')
    choice = input("Enter your choice (1-6): ")
    
    if choice == '1':
        word = input("Enter the word: ")
        meaning = input("Enter the meaning: ")
        dictionary[word] = meaning
        print(f"'{word}' has been added to the dictionary.")
    elif choice == '2':
        word =input('Enter the word to search: ')
        if word in dictionary:
            print(f"The meaning of '{word}' is: {dictionary[word]}")
        else:
            print(f"'{word}' not found in the dictionary.") 
    elif choice == '3':
        if dictionary:
            print("Words in the dictionary:")
            for word, meaning in dictionary.items():
                print(f"{word}: {meaning}")
        else:
            print("The dictionary is empty.")
    elif choice == '4':
        word = input("Enter the word to update: ")
        if word in dictionary:
            new_meaning = input(f"Enter the new meaning for '{word}': ")
            dictionary[word] = new_meaning
            print(f"The meaning of '{word}' has been updated to: {new_meaning}")
        else:
            print(f"'{word}' not found in the dictionary.")
    elif choice == '5':
        word = input("Enter the word to delete: ")
        if word in dictionary:
            del dictionary[word]
            print(f"'{word}' has been deleted from the dictionary.")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")