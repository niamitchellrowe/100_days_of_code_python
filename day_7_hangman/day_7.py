import random
import hangman_art
import hangman_words


lives = 7
secret_word = random.choice(hangman_words.words)
secret_word_length = len(secret_word)



placeholder = ""

for letter in range(len(secret_word)):
    placeholder += "_ "
print(placeholder)

# while loop to let the user guess again

game_over = False
correct_letters = []


while not game_over:
    print(f"************You have {lives}/7 lives left************")


    chosen_letter = input("choose a letter: ").lower()

    if chosen_letter in correct_letters:
        print("You've already guessed this letter. Guess a different letter")

    display = ""

    for letter in secret_word:
        if chosen_letter == letter:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_ "

    print(display)

        # reduce lives
    if chosen_letter not in secret_word:
        lives -= 1
        print(f"{chosen_letter} is not in the hidden word. You lose a life. Try again.")
        if lives == 0:
            game_over = True
            print(f"************The secret word was {secret_word}.************")


    if  "_" not in display:
        game_over = True
        print("You win")

    elif lives == 0:
        game_over = True
        print('You lose')


    # ascii art
    if lives == 6:
        print(hangman_art.stages[6])
    elif lives == 5:
        print(hangman_art.stages[5])
    elif lives == 4:
        print(hangman_art.stages[4])
    elif lives == 3:
        print(hangman_art.stages[3])
    elif lives == 2:
        print(hangman_art.stages[2])
    elif lives == 1:
        print(hangman_art.stages[1])
    elif lives == 0:
        print(hangman_art.stages[0])


