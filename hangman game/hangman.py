import random

# List of words
words = ["python", "apple", "tiger", "robot", "cloud"]

# Select random word
word = random.choice(words)

# Game variables
guessed_letters = []
lives = 6

print("=" * 40)
print("🎮 WELCOME TO HANGMAN GAME 🎮")
print("Guess the word one letter at a time!")
print(f"You have {lives} lives.")
print("=" * 40)

while lives > 0:

    # Display word progress
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check win condition
    if "_" not in display:
        print("\n🎉 Congratulations! You guessed the word!")
        break

    # Get user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter only one alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check correct or wrong guess
    if guess in word:
        print("✅ Correct Guess!")
    else:
        lives -= 1
        print("❌ Wrong Guess!")
        print("❤️ Lives Left:", lives)

# Lose condition
if lives == 0:
    print("\n💀 Game Over!")
    print("The word was:", word)

print("\nThanks for playing Hangman!")