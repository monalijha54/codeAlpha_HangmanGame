
import random

words = ["python", "system", "coding", "student", "program"]

word = random.choice(words)
guessed = []
chances = 6
print("==== WELCOME TO HANGMAN ====")

while chances > 0:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nGuess the word:", display)
    print("Chances left:", chances)

    if all(letter in guessed for letter in word):
        print("\nCongratulations! You Won!")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter!")
        continue

    if guess in guessed:
        print("You already guessed this letter!")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        print("Wrong Guess!")
        chances -= 1

if chances == 0:
    print("\nGAME OVER!")
    print("The correct word was:", word)
