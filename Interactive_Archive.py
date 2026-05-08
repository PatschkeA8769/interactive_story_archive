######################################################################################################################
# PROGRAMMER: Amanda P.
# DATE: May 5, 2025
# INTERACTIVE STORY ARCHIVE
# ALGORITHM:
# 1. Import the re module for regular expression handling.
# 2. In main(), define an options menu that allows the user to read a chapter or search a chapter.
# 3. Call validate_command(menu) to receive a valid command from the user.
# 4. Use a while loop to continuously process commands until the exit condition is reached.
# 5. If command 1 is selected, prompt the user to enter a chapter number and validate it using select_chapter(ch).
# 6. If the chapter exists, call read_chapter(filename) to open and display the full chapter text.
# 7. If the chapter does not exist, prompt the user to try again or exit the loop.
# 8. If command 2 is selected, prompt the user to enter a chapter number and validate it using select_chapter(ch).
# 9. If the chapter exists, prompt the user to enter search words and call search_chapter(filename, words).
# 10. In search_chapter(f, words), open the file and convert the search words to lowercase for case-insensitive matching.
# 11. Read through each line of the file and check if the line contains the search words.
# 12. If a match is found, use a regular expression to split the line into full sentences while preserving punctuation.
# 13. Store all matching sentences in a list.
# 14. After processing the file, print each stored sentence that contains the search words.
# 15. If no matches are found, display a message indicating no results.
# 16. In select_chapter(ch), check whether the input chapter number exists in the predefined set of valid chapters.
# 17. If valid, return the corresponding file path for that chapter.
# 18. In read_chapter(f), open the file and print its full contents.
# 19. In validate_command(menu), display the menu and prompt the user for input.
# 20. Continuously validate input until the user enters a valid command (1 or 2), then return it.
######################################################################################################################
import re
def main():
    '''
    Options menu to interact with the story.
    '''
    # A menu of commands and corresponding options.
    options_menu = ('\nWelcome to Interactive Story Archive.\n'
                    ' 1. Read a chapter.\n'
                    ' 2. Search a chapter.\n')
    # Call validate_command() to receive a command from input.
    command = validate_command(options_menu)
    # While the user does not input 8, select the command's option.
    while command != '8':
        # 1. Read a chapter.
        if command == '1':
            keep_going = 'y'
            while keep_going == 'y':
                chapter = input('Which chapter do you want to read? ')
                filename = select_chapter(chapter)
                if filename:
                    read_chapter(filename)
                    break
                else:
                    print('Chapter does not exist.')
                    keep_going = input('Would you like to read a different chapter? (y for yes) ')

        # 2. Search a chapter.
        elif command == '2':
            keep_going = 'y'
            while keep_going == 'y':
                chapter = input('Which chapter do you want to search? ')
                filename = select_chapter(chapter)
                if filename:
                    keep_searching = 'y'
                    while keep_searching == 'y':
                        words = input('Enter the words you want to search for: ')
                        search_chapter(filename, words)
                        keep_searching = input('Would you like to search the chapter again? (y for yes)')
                    keep_going = input('Would you like to search a different chapter? (y for yes) ')
                else:
                    print('Chapter does not exist.')
                    keep_going = input('Would you like to search a different chapter? (y for yes) ')
                    
        # Call validate_command() to receive a command from input again.
        command = validate_command(options_menu)

def select_chapter(ch):
    '''
    Validates the chapter exists and returns the filename.
    '''
    # Set of chapters.
    chapters = {'1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13'}
    # If the chapter exists, print it.
    if ch in chapters:
        return f'TestData/Chapters/{ch}.txt'
        
def read_chapter(f):
    '''
    Prints a chapter.
    '''
    with open(f, 'r', encoding='utf-8') as infile:
        print(infile.read())

def search_chapter(f, words):
    '''
    Searches a chapter and prints each sentence that contains the words.
    '''
    with open(f, 'r', encoding='utf-8') as infile:
        words = words.lower()
        # Search each line for the words.
        sentences = []
        for line in infile:
            line = line.strip()
            if words in line.lower():
                # Split matching lines into sentences, keeping punctuation.
                matches = re.findall(r'[^.!?]*[^.!?\s](?:[.!?](?:”)?)(?=\s+|$)', line)
                for match in matches:
                    sentences.append(match.strip())
        
        # Print every sentence that contains the words.
        if sentences:
            print()
            for s in sentences:
                print(s)
        else:
            print('There are no results.')

def validate_command(menu):
    '''
    Validate and return an options menu command.
    '''
    # Set of commands.
    commands = {'1', '2'}
    # Display the menu and ask the user to input a command.
    command = input(f'{menu}\nEnter a command: ').strip()
    print()
    # Validate the command.
    while command not in commands:
        command = input(f'{menu}\nInvalid command. Enter a command: ').strip()
        print()
    # Return the command.
    return command

main()
