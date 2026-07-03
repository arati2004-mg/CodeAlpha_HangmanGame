import random

# List of predefined words
words = ["apple", "house", "tiger", "robot", "chair"]

# Choose a random word
word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("=== Welcome to Hangman ===")

while incorrect_guesses < max_attempts:
    # Display the current word
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check if the word is guessed
    if "_" not in display:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct!")
    else:
        incorrect_guesses += 1
        print("Wrong!")
        print("Remaining attempts:", max_attempts - incorrect_guesses)

# If player loses
if incorrect_guesses == max_attempts:
    print("\n💀 Game Over!")
    print("The correct word was:", word)