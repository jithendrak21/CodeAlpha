
import random

# Predefined words
words = ["apple", "mango", "banana", "grapes", "orange"]

# Select a random word
secret_word = random.choice(words)

# Initialize variables
display = ["_"] * len(secret_word)
guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("=" * 35)
print("       WELCOME TO HANGMAN")
print("=" * 35)

while wrong_guesses < max_attempts and "_" in display:

    print("\nWord:", " ".join(display))
    print("Guessed letters:", guessed_letters)
    print("Remaining attempts:", max_attempts - wrong_guesses)

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:

        print("Correct guess!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess

    else:
        wrong_guesses += 1
        print("Wrong guess!")

# Final result
print("\n" + "=" * 35)

if "_" not in display:
    print("CONGRATULATIONS! YOU WON!")
    print("The word was:", secret_word)
else:
    print("GAME OVER!")
    print("The correct word was:", secret_word)

print("=" * 35)
