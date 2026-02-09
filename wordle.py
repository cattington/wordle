#CATHERINE TING

import random
from random import choice
import copy
# To install colorama, run the following command in your VS Code terminal:
# python3 -m pip install colorama
from colorama import Fore, Back, Style, init
init(autoreset=True) #Ends color formatting after each print statement

from wordle_secret_words import get_secret_words
from valid_wordle_guesses import get_valid_wordle_guesses

def get_feedback(guess: str, secret_word: str) -> str:
    '''Generates a feedback string based on comparing a 5-letter guess with the secret word. 
       The feedback string uses the following schema: 
        - Correct letter, correct spot: uppercase letter ('A'-'Z')
        - Correct letter, wrong spot: lowercase letter ('a'-'z')
        - Letter not in the word: '-'

        Args:
            guess (str): The guessed word
            secret_word (str): The secret word

        Returns:
            str: Feedback string, based on comparing guess with the secret word
    
        Examples
        >>> get_feedback("lever", "EATEN")
        '-e-E-'
            
        >>> get_feedback("LEVER", "LOWER")
        'L--ER'
            
        >>> get_feedback("MOMMY", "MADAM")
        'M-m--'
            
        >>> get_feedback("ARGUE", "MOTTO")
        '-----'
    '''
    ### BEGIN SOLUTION

    guess = list(str(guess).upper())
    secret_word = list(secret_word.upper())
    result = ["-","-","-","-","-"]


    secret_word_dict = {}
    for letter in secret_word:
        if letter not in secret_word_dict:
            secret_word_dict[letter] = 1
        else:
            secret_word_dict[letter] += 1
    for i in range(len(guess)):
        if guess[i] in secret_word and secret_word_dict[guess[i]] > 0:
            if guess[i] == secret_word[i]:
                result[i] = guess[i].upper()
                secret_word_dict[guess[i]] -= 1
    for i in range(len(guess)):
        if guess[i] in secret_word and secret_word_dict[guess[i]] > 0:
            if guess[i] != secret_word[i]:
                result[i] = guess[i].lower()
                secret_word_dict[guess[i]] -= 1
           
    return ''.join(result)

def colorama(guess: str, secret_word: str) -> str:
    guess = list(str(guess).upper())
    secret_word = list(secret_word.upper())
    result = ["-","-","-","-","-"]
    secret_word_dict = {}
    for letter in secret_word:
        if letter not in secret_word_dict:
            secret_word_dict[letter] = 1
        else:
            secret_word_dict[letter] += 1
    #CORRECT LETTER, CORRECT PLACEMENT
    for i in range(len(guess)):
        if guess[i] in secret_word and secret_word_dict[guess[i]] > 0:
            if guess[i] == secret_word[i]:
                result[i] = Back.GREEN + guess[i]
                secret_word_dict[guess[i]] -= 1

    #CORRECT LETTER, WRONG PLACEMENT
    for i in range(len(guess)):
        if guess[i] in secret_word and secret_word_dict[guess[i]] > 0:
            if guess[i] != secret_word[i]:
                result[i] = Back.YELLOW + guess[i]
                secret_word_dict[guess[i]] -= 1

    #WRONG LETTER, WRONG PLACEMENT
    for i in range(len(result)): 
        if result[i] == "-":
            result[i] = Back.BLACK + guess[i]
           
    return ''.join(result)

    ### END SOLUTION 

def get_AI_guess(guesses: list[str], feedback: list[str], secret_words: set[str], valid_guesses: set[str]) -> str:
    '''Analyzes feedback from previous guesses/feedback (if any) to make a new guess
        
        Args:
         guesses (list): A list of string guesses, which could be empty
         feedback (list): A list of feedback strings, which could be empty
         secret_words (set): A set of potential secret words
         valid_guesses (set): A set of valid AI guesses
        
        Returns:
         str: a valid guess that is exactly 5 uppercase letters
    '''

    '''HOW TO PLAY WORDLE:
        start with a starting word
        based on that word, next guess should: 
          - doesn't contain any of the incorrect letters
          - have the same correct letters in the same place
          - has yellow letters in different place
          '''

    ### BEGIN SOLUTION
    
    if len(guesses) == 0: 
        return "REACT"
    '''elif len(guesses) == 1:
        return "LINKS"'''

    latest_feedback = feedback[-1]
    incorrect_words = set()
    duplicate_letters = []

    for word in valid_guesses:
        if len(word) != len(set(word)):
            duplicate_letters.append(word)

    for i in range(len(guesses[-1])):
        if latest_feedback[i] == "-":
            for word in valid_guesses: 
                if guesses[-1][i] in word:
                    incorrect_words.add(word)

        elif latest_feedback[i].isupper():
            for word in valid_guesses:
                if guesses[-1][i] != word[i]:
                    incorrect_words.add(word)

        elif latest_feedback[i].islower():
            for word in valid_guesses:
                if guesses[-1][i] == word[i]:
                    incorrect_words.add(word)
                if guesses[-1][i] not in word:
                    incorrect_words.add(word)

    valid_guesses.difference_update(incorrect_words)
    valid_guesses = valid_guesses.difference(set(duplicate_letters))
    duplicate_letters = list(set(duplicate_letters).difference(incorrect_words))
    #print(len(duplicate_letters))
    #print(len(valid_guesses))
    #print(len(duplicate_letters))
    if len(valid_guesses) > 0:
        return random.choice(list(valid_guesses))
    elif len(duplicate_letters) > 0: 
        return random.choice(duplicate_letters)     
    else: 
        return random.choice(list(secret_words))
    
    ### END SOLUTION 

if __name__ == "__main__":
    secret_words = list(get_secret_words())
    valid_guesses = get_valid_wordle_guesses()
    secret_word = random.choice(secret_words)
    guesses = []
    feedback = []    
    game_over = False

    while not game_over:
        guess = input("Please type your guess: ")
        if guess.upper() in valid_guesses:
            guesses.append(guess)

            print(Back.WHITE + "       ")
            for i in range(len(guesses)):
                print(Back.WHITE + " " + colorama(guesses[i], secret_word) + Back.WHITE + " ")
            print(Back.WHITE + "       ")

            if guess.upper() == secret_word:
                print("YOU GOT IT")
                game_over = True
            elif len(guesses) >= 6:
                print("THE WORD WAS: " + secret_word)
                game_over=True

        '''AI CODE
        
        new_guess = get_AI_guess(guesses, feedback, secret_words, valid_guesses)
        guesses.append(new_guess)
        feedback.append(get_feedback(guesses[len(guesses)-1], secret_word))
        
        print(Back.WHITE + "       ")
        for i in range(len(guesses)):
            print(Back.WHITE + " " + colorama(guesses[i], secret_word) + Back.WHITE + " ")
        print(Back.WHITE + "       ")'''
