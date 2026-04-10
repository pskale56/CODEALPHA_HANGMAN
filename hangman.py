import random

words = ["apple", "banana", "grapes", "mango", "orange"]

word = random.choice(words)
guessed_letters = []
tries = 6

print("🎮 Welcome to Hangman Game!")

while tries > 0:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("🎉 You Won! The word was:", word)
        break

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("⚠️ Already guessed!")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        tries -= 1
        print("❌ Wrong guess! Tries left:", tries)

if tries == 0:
    print("💀 You Lost! The word was:", word)
