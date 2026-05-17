import random

print("\n========== HANGMAN GAME ==========\n")

# Different words for the game
word_list = ["computer", "python", "keyboard", "science", "project"]

# Choosing random word
selected_word = random.choice(word_list)

# Empty list to store guessed letters
guessed = []

# Maximum wrong chances
lives = 6

print("Guess the word letter by letter.")

# Main game loop
while lives > 0:

    hidden_word = ""

    # Displaying guessed letters
    for ch in selected_word:
        if ch in guessed:
            hidden_word += ch + " "
        else:
            hidden_word += "_ "

    print("\nWord :", hidden_word)

    # Winning condition
    if "_" not in hidden_word:
        print("\n🎉 You Won the Game!")
        break

    # User input
    letter = input("Enter a letter: ").lower()

    # Validation
    if len(letter) != 1:
        print("Please enter only one letter.")
        continue

    if letter in guessed:
        print("You already entered this letter.")
        continue

    guessed.append(letter)

    # Checking letter
    if letter in selected_word:
        print("Correct Guess : ")
    else:
        lives -= 1
        print("Wrong Guess : ")
        print("Remaining Lives:", lives)

# Losing condition
if lives == 0:
    print("\nGame Over : ")
    print("Correct Word was:", selected_word)